import asyncio
import io
import json
import unittest
from urllib.error import HTTPError, URLError
from unittest.mock import patch

from app.api.server import create_app
from app.conversation.chat import ChatService
from app.generation.gemini import GeminiUnavailable
from interactive_live import (BoundedSessions, InteractiveGeminiTransport, LiveLimitError,
                              SharedLimiter, live_configuration)
from interactive_server import create_deployment_app


class Retriever:
    def retrieve(self, query, k):
        return {'chunks': [{'chunk_id': 'doc:section:001', 'doc': 'Doc',
                'url': 'https://example.test', 'heading_path': ['Doc'],
                'text': 'Device A uses 5 V.', 'score': .9}],
                'latency_ms': {'embed': 1, 'search': 1}}


class Limiter:
    def __init__(self, failure=None):
        self.calls, self.failure = [], failure

    def reserve(self, ip):
        self.calls.append(ip)
        if self.failure:
            raise LiveLimitError(self.failure)


async def request(app, path, data=None):
    body = json.dumps(data).encode() if data is not None else b''
    sent, delivered = [], False
    async def receive():
        nonlocal delivered
        if not delivered:
            delivered = True
            return {'type': 'http.request', 'body': body, 'more_body': False}
        return {'type': 'http.disconnect'}
    async def send(message):
        sent.append(message)
    scope = {'type': 'http', 'asgi': {'version': '3.0'}, 'http_version': '1.1',
             'method': 'POST' if data is not None else 'GET', 'path': path,
             'raw_path': path.encode(), 'query_string': b'',
             'headers': [(b'content-type', b'application/json')], 'scheme': 'http',
             'server': ('test', 80), 'client': ('127.0.0.1', 1), 'root_path': ''}
    await app(scope, receive, send)
    return sent[0]['status'], json.loads(b''.join(m.get('body', b'') for m in sent[1:]))


class InteractiveTests(unittest.TestCase):
    def run_app(self, test, limiter, transport):
        inner = create_app(ChatService(Retriever()))
        app = create_deployment_app(inner, {'model': 'test-model'}, limiter, transport)
        async def run():
            async with app.router.lifespan_context(app):
                await test(app, inner)
        asyncio.run(run())

    def test_live_rewrite_and_answer_never_record_or_check_freeze(self):
        calls, limiter = [], Limiter()
        def transport(model, params, prompt):
            calls.append(prompt)
            if prompt.startswith('You are a conversational'):
                return 'What voltage does Device A use?'
            return json.dumps({'outcome': 'answer', 'answer': '5 V [1]', 'missing': None})
        async def check(app, inner):
            self.assertTrue((await request(app, '/capabilities'))[1]['interactive_live'])
            body = {'session_id': 'session', 'message': 'What voltage does Device A use?',
                    'mode': 'rewrite', 'answer_mode': 'live'}
            with patch('eval.official.check_freeze', side_effect=AssertionError('freeze')), \
                 patch('app.generation.cache.LLMCache.call', side_effect=AssertionError('cache')):
                self.assertEqual((await request(app, '/chat', body))[0], 200)
                status, result = await request(app, '/chat', {**body, 'message': 'What about it?'})
            self.assertEqual(status, 200)
            self.assertEqual(result['rewrite_source'], 'rewrite_live')
            self.assertEqual(result['source'], 'gemini_live')
            self.assertEqual(result['citations'][0]['chunk_id'], 'doc:section:001')
            self.assertEqual(len(inner.state.service.sessions.history('session')), 2)
        self.run_app(check, limiter, transport)
        self.assertEqual(len(calls), 3)
        self.assertEqual(len(limiter.calls), 2)

    def test_denied_and_unavailable_requests_do_not_call_gemini(self):
        async def check(app, inner):
            body = {'session_id': 's', 'message': 'Question?', 'answer_mode': 'live'}
            status, result = await request(app, '/chat', body)
            self.assertEqual((status, result['detail']), (429, 'daily_cap'))
            self.assertEqual((await request(app, '/chat', {**body, 'recording': 'demo'}))[0], 503)
            self.assertEqual((await request(app, '/chat', {**body, 'message': 'x' * 21000}))[0], 413)
        self.run_app(check, Limiter('daily_cap'), lambda *a: self.fail('network'))

    def test_limiter_outage_and_missing_configuration_fail_closed(self):
        async def check(app, inner):
            body = {'session_id': 's', 'message': 'Question?', 'answer_mode': 'live'}
            status, result = await request(app, '/chat', body)
            self.assertEqual((status, result['detail']), (503, 'limiter_unavailable'))
            self.assertEqual(inner.state.service.sessions.history('s'), [])
        self.run_app(check, Limiter('limiter_unavailable'), lambda *a: self.fail('network'))
        with patch.dict('os.environ', {'INTERACTIVE_LIVE_ENABLED': '1'}, clear=True):
            inner = create_app(ChatService(Retriever()))
            app = create_deployment_app(inner, {'model': 'test', 'api_key': ''})
            async def run():
                async with app.router.lifespan_context(app):
                    status, result = await request(app, '/capabilities')
                    self.assertEqual(status, 200)
                    self.assertFalse(result['interactive_live'])
                    self.assertEqual(result['live_status'], 'misconfigured')
                    status, _ = await request(app, '/chat', {'session_id': 's',
                        'message': 'Question?', 'answer_mode': 'live'})
                    self.assertEqual(status, 503)
            asyncio.run(run())

    def test_gemini_failure_is_labelled_fallback(self):
        def fail(*args):
            raise GeminiUnavailable('http_429')
        async def check(app, inner):
            status, result = await request(app, '/chat', {'session_id': 's',
                'message': 'What voltage does Device A use?', 'answer_mode': 'live'})
            self.assertEqual(status, 200)
            self.assertEqual(result['source'], 'extractive')
            self.assertEqual(result['live_warnings'], ['http_429'])
        self.run_app(check, Limiter(), fail)

    def test_shared_reservation_is_fail_closed_and_hides_ip(self):
        limiter = SharedLimiter('https://example.upstash.io', 'token', 's' * 32, 10, 2)
        with patch.object(limiter._opener, 'open', return_value=io.BytesIO(b'{"result":0}')) as call:
            limiter.reserve('192.0.2.1')
            req = call.call_args.args[0]
            command = json.loads(req.data)
            self.assertEqual(command[0], 'EVAL')
            self.assertNotIn('192.0.2.1', req.data.decode())
            self.assertEqual(command[-3:], [10, 2, 2])
        with patch.object(limiter._opener, 'open', side_effect=TimeoutError):
            with self.assertRaisesRegex(LiveLimitError, 'limiter_unavailable'):
                limiter.reserve('192.0.2.1')
        with self.assertRaises(ValueError):
            live_configuration({'api_key': 'key'}, {'INTERACTIVE_LIVE_ENABLED': '1'})

    def test_upstream_attempt_is_single_and_key_stays_out_of_url(self):
        transport = InteractiveGeminiTransport('test-secret')
        error = HTTPError('https://example.test', 429, 'quota', {}, None)
        with patch.object(transport._opener, 'open', side_effect=error) as call:
            with self.assertRaisesRegex(GeminiUnavailable, 'http_429'):
                transport('test-model', {'temperature': 0}, 'question')
            self.assertEqual(call.call_count, 1)
            req = call.call_args.args[0]
            self.assertNotIn('test-secret', req.full_url)
            self.assertEqual(req.get_header('X-goog-api-key'), 'test-secret')
            self.assertTrue(req.full_url.startswith('https://generativelanguage.googleapis.com/'))
        with patch.object(transport._opener, 'open', side_effect=URLError('timeout')) as call:
            with self.assertRaisesRegex(GeminiUnavailable, 'timeout_or_network'):
                transport('test-model', {}, 'question')
            self.assertEqual(call.call_count, 1)
        with patch.object(transport._opener, 'open', return_value=io.BytesIO(
                b'{"candidates":[{"content":{"parts":[{"text":"answer"}]}}]}')):
            self.assertEqual(transport('test-model', {}, 'question'), 'answer')

    def test_sessions_expire_and_remain_isolated(self):
        store = BoundedSessions(max_sessions=2, ttl=10)
        with patch('interactive_live.monotonic', return_value=0):
            for sid in ('a', 'b', 'c'):
                store.append_turn(sid, 'q', 'a', 'r', ['id'])
            self.assertEqual(store.history('a'), [])
            self.assertEqual(len(store.history('b')), 1)
        with patch('interactive_live.monotonic', return_value=11):
            self.assertEqual(store.history('b'), [])
