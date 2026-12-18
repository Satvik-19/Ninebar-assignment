"""Content-addressed LLM record/replay with a network-free replay path."""
import hashlib
import json
import os
from pathlib import Path
import tempfile


class ReplayCacheMiss(RuntimeError):
    """The requested LLM call was not recorded."""


def _reject_secrets(value):
    if isinstance(value,dict):
        for key,item in value.items():
            normalized=str(key).lower().replace('-','_')
            if normalized in {'api_key','apikey','authorization','password','secret','access_token'}:
                raise ValueError('Credentials must not be included in cache parameters')
            _reject_secrets(item)
    elif isinstance(value,(list,tuple)):
        for item in value:_reject_secrets(item)


def cache_key(model, params, prompt):
    _reject_secrets(params)
    body=json.dumps({'model':model,'params':params,'prompt':prompt},sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False)
    return hashlib.sha256(body.encode('utf-8')).hexdigest()


class LLMCache:
    def __init__(self, directory, replay=True, transport=None, refresh=False):
        if replay and refresh:raise ValueError('Replay cannot refresh cache entries')
        self.directory=Path(directory);self.replay=replay;self.transport=transport;self.refresh=refresh;self.last_was_cache_hit=False

    def call(self,model,params,prompt):
        self.last_was_cache_hit=False
        key=cache_key(model,params,prompt);path=self.directory/(key+'.json')
        if path.exists() and not self.refresh:
            data=json.loads(path.read_text(encoding='utf-8'))
            if data.get('key')!=key or cache_key(data['model'],data['params'],data['prompt'])!=key or not isinstance(data.get('response'),str):
                raise ValueError('Invalid LLM cache entry: '+key)
            self.last_was_cache_hit=True
            return data['response']
        if self.replay:
            raise ReplayCacheMiss(f'LLM replay cache miss: {key} (model {model}); record this call in live mode first')
        if self.transport is None:
            raise RuntimeError('Live LLM transport is not configured')
        response=self.transport(model,params,prompt)
        if not isinstance(response,str):raise ValueError('LLM transport must return text')
        self.directory.mkdir(parents=True,exist_ok=True)
        record={'key':key,'model':model,'params':params,'prompt':prompt,'response':response}
        with tempfile.NamedTemporaryFile('w',encoding='utf-8',dir=self.directory,delete=False,suffix='.tmp') as f:
            temporary=f.name
            try:json.dump(record,f,ensure_ascii=False,sort_keys=True,indent=2);f.write('\n')
            except Exception:
                os.unlink(temporary);raise
        os.replace(temporary,path)
        return response
