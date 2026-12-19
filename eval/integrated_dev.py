"""Dev-only retrieval and answer evaluation with independent recorded answers."""
import argparse
from collections import Counter
import json
from pathlib import Path
from statistics import mean
from time import perf_counter

from app.conversation.rewrite import rule_based_result
from app.conversation.row_b import retrieve_row_b
from app.evaluation.normalization import normalize_evidence
from app.generation.answer import answer_question
from app.generation.abstention import DEFAULT_RETRIEVAL_THRESHOLD
from app.generation.cache import LLMCache
from app.generation.config import load_settings
from eval.metrics import bootstrap_ci,score_question,summarize
from eval.run_eval import percentile,machine_specs
from eval.validate_gold import load_gold


def evaluate(questions,retriever,rewrite_cache,answer_cache,model,modes=('A','B','B-offline'),prompt_version=2,threshold=DEFAULT_RETRIEVAL_THRESHOLD,expected_split='dev',require_recorded=False):
    if expected_split not in ('dev','test') or any(q['split']!=expected_split for q in questions):raise ValueError('Unexpected evaluation split')
    output={}
    for mode in modes:
        items=[];relevance=[]
        for q in questions:
            history=q.get('gold_history',[])[-4:]
            begin=perf_counter()
            if mode=='B':
                rec=retrieve_row_b(q['question'],history,retriever,rewrite_cache,model)
                chunks=rec['chunks']; query=rec['rewritten_query'];latency=rec['latency_ms'];rewrite_source=rec['rewrite_source']
            else:
                t=perf_counter();rewrite=rule_based_result(q['question'],history) if mode=='B-offline' else None
                query=rewrite.query if rewrite else q['question'];rewrite_source=rewrite.source if rewrite else 'baseline_original';rewrite_ms=(perf_counter()-t)*1000
                rec=retriever.retrieve(query,5);chunks=rec['chunks'];latency={**rec['latency_ms'],'rewrite':rewrite_ms}
            t=perf_counter()
            # Prior questions are context; prior gold answers and current labels are never passed to generation.
            response=answer_question(q['question'],chunks,answer_cache,model,history=[{'q':h['q']} for h in history],prompt_version=prompt_version,threshold=threshold,
                                     extraction_query=query if mode=='B-offline' and rewrite.source=='rule_resolved' else None)
            if require_recorded and response['source']=='extractive':
                reason=response.get('fallback_reason')
                detail=response.get('failure_detail')
                safe_reason=reason if reason in ('offline_mode','llm_unavailable','malformed_model_output') else 'unknown'
                safe_detail=detail if isinstance(detail,str) and (detail in ('timeout_or_network','invalid_or_empty_response','request_failed') or detail in ('http_429','http_500','http_502','http_503','http_504')) else 'unavailable'
                raise RuntimeError('Official evaluation cannot substitute extractive answers: '+safe_reason+' ('+safe_detail+')')
            latency['generate']=(perf_counter()-t)*1000;latency['total']=(perf_counter()-begin)*1000
            if response.get('fallback_reason')=='llm_unavailable':raise ConnectionError('Live answer unavailable ('+str(response.get('failure_detail') or 'unknown')+'); prior recordings retained')
            if q['answerable']:
                relevance.append((q,[c['text'] for c in chunks]))
                # A stated missing fact is not an asserted answer fact.
                text=normalize_evidence(response['answer'].split('\nMissing:',1)[0]);facts=q['expected_facts']
                correctness=sum(any(normalize_evidence(v) in text for v in group) for group in facts)/len(facts) if facts else None
            else:correctness=None
            items.append({'question_id':q['question_id'],'question':q['question'],'history_questions':[h['q'] for h in history],
                'answerable':q['answerable'],'tags':q['tags'],'history':history,'query':query,'rewrite_source':rewrite_source,'retrieved':chunks,'response':response,
                'fact_coverage':correctness,'retrieval':score_question(q,[c['text'] for c in chunks]),'latency_ms':latency})
        valid=[x['fact_coverage'] for x in items if x['fact_coverage'] is not None]
        predicted=sum(x['response']['abstained'] for x in items);true=sum(x['response']['abstained'] and not x['answerable'] for x in items)
        positives=sum(not x['answerable'] for x in items)
        slices={}
        for label,selected in [('follow-up',[x for x in items if 'follow-up' in x['tags']]),
                               ('standalone',[x for x in items if 'follow-up' not in x['tags']])]:
            values=[x['fact_coverage'] for x in selected if x['fact_coverage'] is not None]
            slices[label]={'n':len(values),'mean':mean(values) if values else None,'ci95':bootstrap_ci(values) if values else None}
        output[mode]={'answer_mode':'extractive' if answer_cache is None else 'gemini_recorded',
            'machine':machine_specs(),'run_conditions':'Model and index warm; one warmup query; replay and live timings are not interchangeable.',
            'retrieval':summarize(relevance),'answer_fact_coverage':{'n':len(valid),'mean':mean(valid),
            'ci95':bootstrap_ci(valid),'slices':slices},'answer_coverage':sum(not x['response']['abstained'] for x in items)/len(items),
            'abstention':{'predicted':predicted,'precision':true/predicted if predicted else None,'recall':true/positives if positives else None},
            'citation_validity':{'valid':sum(bool(x['response']['citations']) for x in items),
                'failures':sum(bool(x['response']['citation_issues']) for x in items)},
            'statuses':dict(Counter(x['response']['outcome'] for x in items)),
            'latency_ms':{s:{'p50':percentile([x['latency_ms'][s] for x in items],.5),
                             'p95':percentile([x['latency_ms'][s] for x in items],.95)} for s in ('rewrite','embed','search','generate','total')},
            'questions':items}
    return output


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--live',action='store_true');parser.add_argument('--output',required=True)
    parser.add_argument('--extractive',action='store_true',help='Use no LLM for answers')
    parser.add_argument('--answer-prompt-version',type=int,choices=(2,3),default=2)
    parser.add_argument('--threshold',type=float,default=DEFAULT_RETRIEVAL_THRESHOLD)
    parser.add_argument('--rows',nargs='+',choices=('A','B','B-offline'),default=('A','B','B-offline'))
    args=parser.parse_args();path=Path(args.output)
    if path.exists():parser.error('Output exists; recordings are never overwritten')
    if args.live and args.extractive:parser.error('--live cannot be combined with --extractive')
    from app.retrieval.dense import open_local_baseline
    from app.generation.gemini import GeminiTransport
    settings=load_settings();transport=GeminiTransport(settings['api_key']) if args.live else None
    cache_dir='cache/answer_grounding_dev' if args.answer_prompt_version==2 else 'cache/answer_grounding_v3_dev'
    answers=None if args.extractive else LLMCache(cache_dir,replay=not args.live,transport=transport)
    rewrites=LLMCache('cache/rewrite_dev_v2',replay=True)
    questions=[q for q in load_gold('eval/gold') if q['split']=='dev']
    retriever=open_local_baseline(Path.cwd())
    try:
        retriever.retrieve('warmup',5)
        result=evaluate(questions,retriever,rewrites,answers,settings['model'],args.rows,args.answer_prompt_version,args.threshold)
    finally:retriever.close()
    path.write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf8')
    print('Dev evaluation complete:',', '.join(result))


if __name__=='__main__':main()
