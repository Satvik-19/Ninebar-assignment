"""Container entry point for interactive live access; official evaluation stays separate."""
from contextlib import asynccontextmanager
from time import monotonic
from collections import OrderedDict
from threading import BoundedSemaphore, Lock

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse

from app.api.server import ChatRequest, create_app
from app.conversation.chat import ChatService
from app.generation.config import load_settings
from app.generation.gemini import GeminiUnavailable
from app.generation.cache import ReplayCacheMiss
from interactive_live import (BoundedSessions, InteractiveGeminiTransport, InteractiveLLM,
                              LiveLimitError, client_address, live_configuration)


class ChatBodyLimit:
    """Bound even chunked request bodies before JSON decoding."""
    def __init__(self, app, limit=20000):
        self.app, self.limit = app, limit

    async def __call__(self, scope, receive, send):
        if scope['type'] != 'http' or scope['path'] != '/chat' or scope['method'] != 'POST':
            return await self.app(scope, receive, send)
        body = bytearray()
        while True:
            message = await receive()
            if message['type'] == 'http.disconnect':
                return
            body.extend(message.get('body', b''))
            if len(body) > self.limit:
                return await JSONResponse({'detail': 'Request too large'}, status_code=413)(scope, receive, send)
            if not message.get('more_body', False):
                break
        delivered = False
        async def replay():
            nonlocal delivered
            if not delivered:
                delivered = True
                return {'type': 'http.request', 'body': bytes(body), 'more_body': False}
            return await receive()
        await self.app(scope, replay, send)


class LocalRequests:
    """Bound keyless traffic and limiter traffic per instance; live also requires Redis."""
    def __init__(self):
        self.entries, self.lock = OrderedDict(), Lock()

    def allow(self, ip):
        with self.lock:
            now = int(monotonic() // 60)
            while self.entries and next(iter(self.entries.values()))[0] != now:
                self.entries.popitem(last=False)
            minute, count = self.entries.get(ip, (now, 0))
            if count >= 60 or (ip not in self.entries and len(self.entries) >= 4096):
                return False
            self.entries[ip] = (minute, count + 1)
            return True


class ObservedTransport:
    """At most two upstream attempts per reserved request, with sanitized diagnostics."""
    def __init__(self, transport):
        self.transport, self.attempts, self.warnings = transport, 0, []

    def __call__(self, model, params, prompt):
        if self.attempts >= 2:
            raise RuntimeError('Interactive call budget exhausted')
        self.attempts += 1
        try:
            return self.transport(model, params, prompt)
        except GeminiUnavailable as exc:
            self.warnings.append(exc.reason)
            raise


def create_deployment_app(inner=None, settings=None, limiter=None, transport=None):
    inner = inner if inner is not None else create_app()
    local = LocalRequests()
    slots = BoundedSemaphore(4)

    @asynccontextmanager
    async def lifespan(app):
        config = settings if settings is not None else load_settings()
        try:
            shared = limiter if limiter is not None else live_configuration(config)
            live_status = 'enabled' if shared else 'disabled'
        except ValueError:
            shared, live_status = None, 'misconfigured'
        async with inner.router.lifespan_context(inner):
            inner.state.service.sessions = BoundedSessions()
            inner.state.demo_replay.sessions = BoundedSessions()
            app.state.live_config = config
            app.state.limiter = shared
            app.state.live_status = live_status
            app.state.transport = transport or (InteractiveGeminiTransport(config['api_key']) if shared else None)
            yield

    app = FastAPI(lifespan=lifespan)
    app.add_middleware(ChatBodyLimit)

    @app.get('/capabilities')
    def capabilities():
        return {'interactive_live': app.state.limiter is not None, 'live_status': app.state.live_status}

    @app.post('/chat')
    def chat(body: ChatRequest, request: Request):
        if body.recording not in ('default', 'demo'):
            raise HTTPException(400, 'Invalid recording set')
        try:
            try:
                ip = client_address(request)
            except LiveLimitError:
                if body.answer_mode == 'live':
                    raise
                ip = request.client.host if request.client else 'unknown'
            if not local.allow(ip):
                raise LiveLimitError('rate_limit')
            if body.answer_mode == 'live':
                if body.recording != 'default' or app.state.limiter is None:
                    raise HTTPException(503, 'live_unavailable')
                # Validate before reserving budget.
                import re
                if (not re.fullmatch(r'[A-Za-z0-9_-]{1,64}', body.session_id) or
                        not body.message.strip() or len(body.message) > 4000 or
                        body.mode not in ('baseline', 'rewrite', 'offline')):
                    raise HTTPException(400, 'Invalid chat request')
                if not slots.acquire(blocking=False):
                    raise LiveLimitError('server_busy')
                try:
                    app.state.limiter.reserve(ip)
                    observed = ObservedTransport(app.state.transport)
                    base = inner.state.service
                    service = ChatService(base.retriever, InteractiveLLM(observed), InteractiveLLM(observed),
                                          app.state.live_config['model'], base.threshold)
                    service.sessions, service.lock = base.sessions, base.lock
                    result = service.chat(body.session_id, body.message, body.mode, 'live')
                    if observed.warnings:
                        result['live_warnings'] = list(observed.warnings)
                    return result
                finally:
                    slots.release()
            target = inner.state.demo_replay if body.recording == 'demo' else inner.state.service
            return target.chat(body.session_id, body.message, body.mode, body.answer_mode)
        except LiveLimitError as exc:
            reason = str(exc)
            raise HTTPException(429 if reason in ('daily_cap', 'rate_limit', 'server_busy') else 503, reason) from None
        except ReplayCacheMiss as exc:
            raise HTTPException(409, str(exc)) from exc
        except ValueError as exc:
            raise HTTPException(400, str(exc)) from exc

    app.mount('/', inner)
    return app


app = create_deployment_app()
