"""Deployment-only live access. Official recording and replay use their existing paths."""
from collections import OrderedDict
import hashlib
import hmac
import json
import os
import re
from threading import RLock
from time import monotonic
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

from app.conversation.session import SessionStore
from app.generation.gemini import GeminiUnavailable


class LiveLimitError(Exception):
    """A safe, public reason for denying a live request."""


class BoundedSessions(SessionStore):
    """Instance-local, expiring history; never retain more than max_sessions."""
    def __init__(self, max_sessions=256, ttl=1800):
        super().__init__()
        self.max_sessions, self.ttl = max_sessions, ttl
        self._seen = OrderedDict()
        self._mutex = RLock()

    def _prune(self):
        now = monotonic()
        while self._seen:
            key, stamp = next(iter(self._seen.items()))
            if now - stamp < self.ttl and len(self._seen) <= self.max_sessions:
                break
            self._seen.pop(key)
            self._sessions.pop(key, None)

    def history(self, session_id):
        with self._mutex:
            self._prune()
            return super().history(session_id)

    def append_turn(self, session_id, *args):
        with self._mutex:
            super().append_turn(session_id, *args)
            self._seen[session_id] = monotonic()
            self._seen.move_to_end(session_id)
            self._prune()


class InteractiveLLM:
    """Never reads or writes experimental or demo recordings."""
    replay = False
    last_was_cache_hit = False

    def __init__(self, transport):
        self.transport = transport

    def call(self, model, params, prompt):
        return self.transport(model, params, prompt)


# Reserve up to two potential calls per request before either call occurs. Redis executes
# the check and increment atomically. No retries are made to Gemini.
RESERVE = """
local now = redis.call('TIME')
local day = math.floor(tonumber(now[1]) / 86400)
local minute = math.floor(tonumber(now[1]) / 60)
local g = redis.call('HMGET', KEYS[1], 'day', 'count')
local p = redis.call('HMGET', KEYS[2], 'minute', 'count')
local gc = tonumber(g[1]) == day and tonumber(g[2]) or 0
local pc = tonumber(p[1]) == minute and tonumber(p[2]) or 0
local units = tonumber(ARGV[3])
if gc + units > tonumber(ARGV[1]) then return 1 end
if pc >= tonumber(ARGV[2]) then return 2 end
redis.call('HSET', KEYS[1], 'day', day, 'count', gc + units)
redis.call('EXPIRE', KEYS[1], 172800)
redis.call('HSET', KEYS[2], 'minute', minute, 'count', pc + 1)
redis.call('EXPIRE', KEYS[2], 120)
return 0
"""


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


class InteractiveGeminiTransport:
    """One attempt to the fixed Google endpoint; never forward credentials on redirects."""
    def __init__(self, api_key):
        if not api_key:
            raise ValueError('GEMINI_API_KEY is required')
        self._api_key = api_key
        self._opener = build_opener(NoRedirect())

    def __call__(self, model, params, prompt):
        name = model.removeprefix('models/')
        if not re.fullmatch(r'[A-Za-z0-9._-]+', name):
            raise ValueError('Invalid Gemini model name')
        if set(params) - {'temperature', 'maxOutputTokens', 'responseMimeType', 'topP', 'topK'}:
            raise ValueError('Unsupported Gemini generation parameter')
        body = json.dumps({'contents': [{'role': 'user', 'parts': [{'text': prompt}]}],
                           'generationConfig': params}, ensure_ascii=False).encode('utf-8')
        request = Request('https://generativelanguage.googleapis.com/v1beta/models/' + name + ':generateContent',
                          data=body, method='POST',
                          headers={'Content-Type': 'application/json', 'x-goog-api-key': self._api_key})
        try:
            with self._opener.open(request, timeout=12) as response:
                raw = response.read(1000001)
            if len(raw) > 1000000:
                raise ValueError('Oversized response')
            data = json.loads(raw)
            text = ''.join(part.get('text', '') for part in data['candidates'][0]['content']['parts'])
            if not text:
                raise ValueError('Empty response')
            return text
        except HTTPError as exc:
            raise GeminiUnavailable(f'http_{exc.code}') from None
        except (TimeoutError, OSError, URLError):
            raise GeminiUnavailable('timeout_or_network') from None
        except (KeyError, IndexError, TypeError, AttributeError, ValueError):
            raise GeminiUnavailable('invalid_or_empty_response') from None


class SharedLimiter:
    """Upstash Redis REST atomic daily reservation and per-IP minute limit."""
    def __init__(self, url, token, secret, daily_calls=100, per_minute=5):
        parsed = urlsplit(url)
        if (parsed.scheme != 'https' or not parsed.hostname or
                not parsed.hostname.endswith('.upstash.io') or parsed.username or
                parsed.password or parsed.port or parsed.path not in ('', '/') or
                parsed.query or parsed.fragment or not token or len(secret) < 32 or
                not 2 <= daily_calls <= 1000000 or not 1 <= per_minute <= 1000):
            raise ValueError('Invalid interactive limiter configuration')
        self.url, self._token, self._secret = url, token, secret.encode()
        self.daily_calls, self.per_minute = daily_calls, per_minute
        self._opener = build_opener(NoRedirect())

    def reserve(self, ip, units=2):
        if units not in (0, 2):
            raise ValueError('Invalid reservation')
        digest = hmac.new(self._secret, ip.encode(), hashlib.sha256).hexdigest()
        command = ['EVAL', RESERVE, 2, 'ninebar:interactive:global',
                   'ninebar:interactive:ip:' + digest, self.daily_calls, self.per_minute, units]
        request = Request(self.url, data=json.dumps(command).encode(), method='POST',
                          headers={'Authorization': 'Bearer ' + self._token,
                                   'Content-Type': 'application/json'})
        try:
            with self._opener.open(request, timeout=5) as response:
                result = json.load(response).get('result')
            if type(result) is not int or result not in (0, 1, 2):
                raise ValueError('Invalid limiter response')
        except Exception:
            raise LiveLimitError('limiter_unavailable') from None
        if result:
            raise LiveLimitError('daily_cap' if result == 1 else 'rate_limit')


def live_configuration(settings, environ=None):
    env = os.environ if environ is None else environ
    if env.get('INTERACTIVE_LIVE_ENABLED', '0') != '1':
        return None
    if not settings['api_key']:
        raise ValueError('Interactive live mode requires GEMINI_API_KEY')
    try:
        return SharedLimiter(env.get('UPSTASH_REDIS_REST_URL', ''),
                             env.get('UPSTASH_REDIS_REST_TOKEN', ''),
                             env.get('LIVE_RATE_LIMIT_SECRET', ''),
                             int(env.get('LIVE_DAILY_CALL_CAP', '100')),
                             int(env.get('LIVE_REQUESTS_PER_MINUTE', '5')))
    except (TypeError, ValueError):
        raise ValueError('Invalid interactive limiter configuration') from None


def client_address(request, environ=None):
    env = os.environ if environ is None else environ
    if env.get('VERCEL') == '1':
        # Vercel overwrites X-Forwarded-For at its edge.
        address = request.headers.get('x-forwarded-for', '').split(',')[0].strip()
    else:
        address = request.client.host if request.client else ''
    import ipaddress
    try:
        return str(ipaddress.ip_address(address))
    except ValueError:
        raise LiveLimitError('client_address_unavailable') from None
