"""Small API over the local conversational pipeline."""
from contextlib import asynccontextmanager
import json
from pathlib import Path
from urllib.parse import urlparse
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from app.conversation.chat import ChatService
from app.generation.cache import LLMCache, ReplayCacheMiss
from app.generation.config import load_settings
from app.retrieval.dense import open_local_baseline
from eval.validate_gold import load_chunks


class ChatRequest(BaseModel):
    session_id: str
    message: str
    mode: str = 'offline'
    answer_mode: str = 'extractive'
    recording: str = 'default'


def create_app(service=None):
    @asynccontextmanager
    async def lifespan(app):
        if service is None:
            settings=load_settings();retriever=open_local_baseline(Path.cwd())
            app.state.service=ChatService(retriever,LLMCache('cache/rewrite_dev_v2',replay=True),
                                          LLMCache('cache/answer_grounding_v3_dev',replay=True),model=settings['model'])
            app.state.demo_replay=ChatService(retriever,LLMCache('cache/demo_rewrites',replay=True),
                                              LLMCache('cache/demo_answers',replay=True),model=settings['model'])
            app.state.demo_live=None
            if not settings['replay'] and settings['api_key']:
                from app.generation.gemini import GeminiTransport
                transport=GeminiTransport(settings['api_key'])
                app.state.demo_live=ChatService(retriever,LLMCache('cache/demo_rewrites',replay=False,transport=transport),
                                                LLMCache('cache/demo_answers',replay=False,transport=transport),model=settings['model'])
        else:app.state.service=service;app.state.demo_replay=service;app.state.demo_live=None
        manifest=json.loads(Path('data/manifest.json').read_text(encoding='utf8'))
        pages={Path(urlparse(p['url']).path).stem:p for p in manifest['pages']}
        app.state.sources={x['id']:{**x,'url':pages[x['page']]['url'],'doc':pages[x['page']]['title']}
                           for x in load_chunks('data/parsed')}
        yield
        if service is None:retriever.close()
    app=FastAPI(lifespan=lifespan)
    @app.get('/')
    def index():return FileResponse('static/index.html')
    @app.get('/health')
    def health():return {'status':'ok'}
    @app.get('/sources/{chunk_id}')
    def source(chunk_id:str):
        value=app.state.sources.get(chunk_id)
        if value is None:raise HTTPException(404,'Source not found')
        return value
    @app.post('/chat')
    def chat(request:ChatRequest):
        if request.recording not in ('default','demo'):raise HTTPException(400,'Invalid recording set')
        target=app.state.service
        if request.answer_mode=='live':
            from eval.official import check_freeze
            try:check_freeze()
            except RuntimeError as exc:raise HTTPException(409,str(exc)) from exc
            target=app.state.demo_live
        elif request.recording=='demo':target=app.state.demo_replay
        if target is None:raise HTTPException(400,'Live generation requires REPLAY=0 and a local API key')
        try:return target.chat(request.session_id,request.message,request.mode,request.answer_mode)
        except ValueError as exc:raise HTTPException(400,str(exc)) from exc
        except ReplayCacheMiss as exc:raise HTTPException(409,str(exc)) from exc
    return app


app=create_app()
