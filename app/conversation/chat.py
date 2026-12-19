"""Session-scoped composition of retrieval, rewriting and answer generation."""
import re
from threading import RLock
from time import perf_counter

from app.conversation.rewrite import rule_based_result
from app.conversation.row_b import retrieve_row_b
from app.conversation.session import SessionStore
from app.generation.answer import answer_question
from app.generation.abstention import DEFAULT_RETRIEVAL_THRESHOLD
from app.generation.cache import ReplayCacheMiss


class ChatService:
    def __init__(self, retriever, rewrite_cache=None, answer_cache=None, model='', threshold=DEFAULT_RETRIEVAL_THRESHOLD):
        self.retriever, self.rewrite_cache, self.answer_cache = retriever, rewrite_cache, answer_cache
        self.model, self.threshold = model, threshold
        self.sessions, self.lock = SessionStore(), RLock()

    def chat(self, session_id, message, mode='offline', answer_mode=None):
        if not isinstance(session_id,str) or not re.fullmatch(r'[A-Za-z0-9_-]{1,64}',session_id):
            raise ValueError('Invalid session ID')
        if not isinstance(message,str) or not message.strip() or len(message)>4000:
            raise ValueError('Message must contain 1 to 4000 characters')
        if mode not in ('baseline','rewrite','offline'):
            raise ValueError('Invalid retrieval mode')
        if answer_mode not in (None,'extractive','replay','live'):
            raise ValueError('Invalid answer mode')
        if answer_mode=='replay' and self.answer_cache is None:
            raise ValueError('Answer replay cache is required')
        if answer_mode=='live' and (self.answer_cache is None or self.answer_cache.replay):
            raise ValueError('Live generation is not enabled')
        answer_cache=None if answer_mode=='extractive' else self.answer_cache
        started=perf_counter()
        with self.lock:
            history=self.sessions.history(session_id)
            try:
                if mode=='rewrite':
                    if self.rewrite_cache is None: raise ValueError('Rewrite replay cache is required')
                    result=retrieve_row_b(message,history,self.retriever,self.rewrite_cache,self.model)
                    query=result['rewritten_query']; rewrite_source=result['rewrite_source']; reason=result['fallback_reason']
                    chunks=result['chunks']; latency=result['latency_ms']
                else:
                    start=perf_counter()
                    rewrite=rule_based_result(message,history) if mode=='offline' else None
                    query=rewrite.query if rewrite else message
                    rewrite_source=rewrite.source if rewrite else 'baseline_original'
                    reason=rewrite.fallback_reason if rewrite else None
                    rewrite_ms=(perf_counter()-start)*1000
                    result=self.retriever.retrieve(query,5)
                    chunks=result['chunks'];latency={**result['latency_ms'],'rewrite':rewrite_ms}
            except ReplayCacheMiss:
                raise
            except (OSError,RuntimeError) as exc:
                return {'session_id':session_id,'answer':'Retrieval failed; no answer is available.', 'citations':[],
                        'outcome':'abstain','abstained':True,'rewritten_query':message,'mode':mode,
                        'rewrite_source':'retrieval_error','fallback_reason':None,'latency_ms':{'total':(perf_counter()-started)*1000},
                        'error':'retrieval_failed'}
            gen_start=perf_counter()
            # Previous questions are intent context only for visibly dependent turns.
            contextual=bool(re.search(r'\b(?:it|its|they|them|those|that|one|ones)\b',message,re.I)
                            or re.match(r'^\s*(?:and|what about|how about)\b',message,re.I))
            answer=answer_question(message,chunks,answer_cache,self.model,threshold=self.threshold,
                                   history=history if contextual else (),prompt_version=3,
                                   extraction_query=query if rewrite_source=='rule_resolved' else None)
            latency['generate']=(perf_counter()-gen_start)*1000;latency['total']=(perf_counter()-started)*1000
            self.sessions.append_turn(session_id,message,answer['answer'],query,[c['chunk_id'] for c in chunks])
            return {**answer,'session_id':session_id,'rewritten_query':query,'mode':mode,'rewrite_source':rewrite_source,
                    'rewrite_fallback_reason':reason,'retrieved_chunk_ids':[c['chunk_id'] for c in chunks], 'latency_ms':latency}
