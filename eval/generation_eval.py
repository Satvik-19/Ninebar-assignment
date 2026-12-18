"""Evaluate generation signals independently, without leaking gold into prompts."""
import argparse
from collections import Counter
import json
from pathlib import Path
from statistics import mean

from app.evaluation.normalization import normalize_evidence
from app.generation.answer import answer_question


def evaluate_generation(questions,retrieve,cache,model,threshold=None,strict_live=False):
    """Gold facts are used only after the generation call returns."""
    details=[]
    for row in questions:
        try:chunks=retrieve(row['question'],5)['chunks'];retrieval_error=False
        except Exception:chunks=[];retrieval_error=True
        response=answer_question(row['question'],chunks,cache,model,threshold=threshold,retrieval_error=retrieval_error)
        if strict_live and (retrieval_error or response.get('fallback_reason')=='llm_unavailable'):
            raise ConnectionError('Live generation unavailable ('+str(response.get('failure_detail') or 'retrieval_error')+'); stopped without fabricating missing caches')
        coverage=None
        if row['answerable'] and not retrieval_error:
            groups=row.get('expected_facts',[])
            answer=normalize_evidence(response['answer'])
            coverage=(sum(any(normalize_evidence(v) in answer for v in group) for group in groups)/len(groups)) if groups else None
        details.append({'question_id':row['question_id'],'question':row['question'],'answerable':row['answerable'],
                        'retrieved':[{key:c.get(key) for key in ('chunk_id','doc','url','heading_path','text')} for c in chunks],
                        'response':response,'expected_fact_coverage':coverage})
    valid=[d['expected_fact_coverage'] for d in details if d['expected_fact_coverage'] is not None]
    eligible=[d for d in details if d['response'].get('error') is None]
    predicted=sum(d['response']['abstained'] for d in eligible)
    positives=sum(not d['answerable'] for d in eligible)
    true_positive=sum(d['response']['abstained'] and not d['answerable'] for d in eligible)
    invalid=sum(any(x in d['response']['citation_issues'] for x in ('unretrieved_citation','malformed_citation','missing_source_metadata','ambiguous_retrieval_context')) for d in eligible)
    missing=sum('missing_citation' in d['response']['citation_issues'] for d in eligible)
    return {'n':len(details),'retrieval_errors':len(details)-len(eligible),'score_threshold':threshold,'sources':dict(Counter(d['response']['source'] for d in details)),
            'answer_correctness':{'n':len(valid),'mean_expected_fact_coverage':mean(valid) if valid else None},
            'abstention':{'precision':true_positive/predicted if predicted else None,'recall':true_positive/positives if positives else None,
                          'predicted':predicted,'unanswerable':positives},
            'citation_validity':{'responses_with_valid_citations':sum(bool(d['response']['citations']) for d in eligible),
                                 'responses_with_malformed_citations':sum('malformed_citation' in d['response']['citation_issues'] for d in eligible),
                                 'responses_with_invalid_citations':invalid,'responses_missing_required_citations':missing,
                                 'validation_failures':sum(d['response'].get('failure_reason')=='citation_validation_failed' for d in eligible)},
            'citation_support':None,'questions':details}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mode',choices=('extractive','gemini'),default='extractive')
    parser.add_argument('--split',choices=('dev','test','all'),default='dev')
    parser.add_argument('--live',action='store_true',help='Call Gemini instead of replaying cached calls')
    parser.add_argument('--refresh',action='store_true',help='Regenerate existing live cache entries')
    parser.add_argument('--output',default='eval/results/generation_dev.json')
    parser.add_argument('--cache-dir',default='cache',help='Separate cache directory for a labelled recording or replay')
    args=parser.parse_args()
    from eval.validate_gold import load_gold
    from app.retrieval.dense import open_local_baseline
    from app.generation.config import load_settings
    from app.generation.cache import LLMCache
    from app.generation.gemini import GeminiTransport
    settings=load_settings();cache=None;model=settings['model']
    if args.live:settings['replay']=False
    if args.refresh and (args.mode!='gemini' or settings['replay']):parser.error('--refresh requires live Gemini mode')
    if args.mode=='gemini':
        if not model:parser.error('GEMINI_MODEL is required for Gemini record or replay')
        transport=None if settings['replay'] else GeminiTransport(settings['api_key'])
        cache=LLMCache(Path(args.cache_dir),replay=settings['replay'],transport=transport,refresh=args.refresh)
    rows=[r for r in load_gold('eval/gold') if args.split=='all' or r['split']==args.split]
    retriever=open_local_baseline(Path.cwd())
    try:
        try:report=evaluate_generation(rows,retriever.retrieve,cache,model,strict_live=cache is not None and not settings['replay'])
        except (ConnectionError,RuntimeError) as exc:
            print('Generation evaluation stopped:',exc);return 1
    finally:retriever.close()
    report['split']=args.split;report['mode']=args.mode;report['model']=model if args.mode=='gemini' else None
    path=Path(args.output);path.parent.mkdir(parents=True,exist_ok=True);path.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
    print(f"Generation evaluation complete: {report['n']} questions; sources {report['sources']}; citation support not reviewed.")
    return 0


if __name__=='__main__':raise SystemExit(main())
