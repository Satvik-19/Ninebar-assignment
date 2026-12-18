"""Load local Gemini settings without printing secrets or requiring dotenv."""
import os
from pathlib import Path


def load_settings(path=Path('.env')):
    values={}
    if Path(path).is_file():
        for line in Path(path).read_text(encoding='utf-8-sig').splitlines():
            line=line.strip()
            if not line or line.startswith('#') or '=' not in line:continue
            key,value=line.split('=',1);key=key.strip()
            if key in {'GEMINI_API_KEY','GEMINI_MODEL','REPLAY'}:
                values[key]=value.strip().strip('"').strip("'")
    for key in ('GEMINI_API_KEY','GEMINI_MODEL','REPLAY'):
        if key in os.environ:values[key]=os.environ[key]
    replay=values.get('REPLAY','1')
    if replay not in ('0','1'):raise ValueError('REPLAY must be 0 or 1')
    return {'api_key':values.get('GEMINI_API_KEY',''),'model':values.get('GEMINI_MODEL') or 'gemini-3.5-flash-lite','replay':replay=='1'}
