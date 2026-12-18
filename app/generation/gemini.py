"""Minimal Gemini REST transport; secrets are sent only in request headers."""
import json
import re
import socket
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


class GeminiUnavailable(ConnectionError):
    """Sanitized service failure suitable for status reporting."""
    def __init__(self,reason):
        self.reason=reason
        super().__init__('Gemini unavailable: '+reason)


class GeminiTransport:
    def __init__(self,api_key,timeout=30,retries=2):
        if not api_key:raise ValueError('GEMINI_API_KEY is required for live mode')
        if retries<0 or retries>3:raise ValueError('Retries must be between 0 and 3')
        self._api_key=api_key;self.timeout=timeout;self.retries=retries

    def __call__(self,model,params,prompt):
        name=model.removeprefix('models/')
        if not re.fullmatch(r'[A-Za-z0-9._-]+',name):raise ValueError('Invalid Gemini model name')
        if set(params)-{'temperature','maxOutputTokens','responseMimeType','topP','topK'}:
            raise ValueError('Unsupported Gemini generation parameter')
        body=json.dumps({'contents':[{'role':'user','parts':[{'text':prompt}]}],'generationConfig':params},ensure_ascii=False).encode('utf-8')
        url='https://generativelanguage.googleapis.com/v1beta/models/'+name+':generateContent'
        for attempt in range(self.retries+1):
            request=Request(url,data=body,headers={'Content-Type':'application/json','x-goog-api-key':self._api_key},method='POST')
            try:
                with urlopen(request,timeout=self.timeout) as response:data=json.load(response)
                parts=data['candidates'][0]['content']['parts']
                text=''.join(part.get('text','') for part in parts)
                if not text:raise ValueError('Empty Gemini response')
                return text
            except HTTPError as exc:
                if exc.code not in (429,500,502,503,504) or attempt==self.retries:
                    raise GeminiUnavailable(f'http_{exc.code}') from None
            except (TimeoutError,socket.timeout,URLError):
                if attempt==self.retries:raise GeminiUnavailable('timeout_or_network') from None
            except (KeyError,IndexError,TypeError,json.JSONDecodeError,ValueError):
                raise GeminiUnavailable('invalid_or_empty_response') from None
            time.sleep(min(2**attempt,4))
        raise GeminiUnavailable('request_failed')
