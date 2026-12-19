"""Common-generator A/B/B-offline evaluation and explicitly gated recording."""
import argparse
import hashlib
import json
from pathlib import Path
import random
import re
from statistics import mean
import subprocess

from app.generation.abstention import DEFAULT_RETRIEVAL_THRESHOLD
from app.generation.cache import LLMCache
from app.generation.config import load_settings
from eval.integrated_dev import evaluate
from eval.rewrite_recovery import RewriteEventCache, derive_recovery
from eval.metrics import bootstrap_ci
from eval.run_eval import percentile
from eval.validate_gold import load_gold

SEED=0
SAMPLES=1000


def _ratio_ci(rows,numerator,denominator):
    rng=random.Random(SEED);values=[]
    for _ in range(SAMPLES):
        sample=[rng.choice(rows) for _ in rows]
        d=sum(denominator(x) for x in sample)
        if d:values.append(sum(numerator(x) for x in sample)/d)
    if not values:return None
    return [percentile(values,.025),percentile(values,.975)]


def quality(items):
    result={}
    for label,subset in [('overall',items),('follow-up',[x for x in items if 'follow-up' in x['tags']]),
                         ('standalone',[x for x in items if 'follow-up' not in x['tags']])]:
        if not subset:continue
        covered=[float(not x['response']['abstained']) for x in subset]
        facts=[x['fact_coverage'] for x in subset if x['fact_coverage'] is not None]
        relevant=[x for x in subset if not x['response']['abstained']]
        predicted=sum(x['response']['abstained'] for x in subset)
        positive=sum(not x['answerable'] for x in subset)
        true=sum(x['response']['abstained'] and not x['answerable'] for x in subset)
        result[label]={'n':len(subset),'answer_coverage':{'mean':mean(covered),'ci95':bootstrap_ci(covered)},
            'expected_fact_correctness':{'n':len(facts),'mean':mean(facts) if facts else None,'ci95':bootstrap_ci(facts) if facts else None},
            'abstention':{'predicted':predicted,'unanswerable':positive,'true_positive':true,
              'precision':true/predicted if predicted else None,'recall':true/positive if positive else None,
              'precision_ci95':_ratio_ci(subset,lambda x:x['response']['abstained'] and not x['answerable'],lambda x:x['response']['abstained']),
              'recall_ci95':_ratio_ci(subset,lambda x:x['response']['abstained'] and not x['answerable'],lambda x:not x['answerable'])},
            'citation_validity':{'n_all_responses':len(subset),'n_non_abstaining':len(relevant),
              'valid':sum(bool(x['response']['citations']) and not x['response']['citation_issues'] for x in relevant),
              'flagged_responses_all_outcomes':sum(bool(x['response']['citation_issues']) for x in subset),
              'validity_ci95':bootstrap_ci([float(bool(x['response']['citations']) and not x['response']['citation_issues']) for x in relevant]) if relevant else None}}
    return result


def check_freeze():
    """Official recording requires a committed freeze following implementation."""
    path=Path('eval/results/FREEZE.md')
    if not path.is_file() or 'Implementation commit: PENDING' in path.read_text(encoding='utf8'):
        raise RuntimeError('Complete and commit the reviewed implementation and FREEZE.md before live recording')
    match=re.search(r'^Implementation commit: ([0-9a-f]{40})$',path.read_text(encoding='utf8'),re.MULTILINE)
    if not match:raise RuntimeError('FREEZE.md must name the full implementation commit')
    try:
        subprocess.run(['git','cat-file','-e','HEAD:eval/results/FREEZE.md'],check=True,capture_output=True)
        subprocess.run(['git','merge-base','--is-ancestor',match.group(1),'HEAD'],check=True,capture_output=True)
        freeze_commit=subprocess.check_output(['git','log','-1','--format=%H','--',str(path)],text=True).strip()
        if freeze_commit==match.group(1):raise RuntimeError('Freeze must be committed after implementation')
        frozen=['app','data/raw','data/parsed','data/manifest.json','eval/gold','eval/metrics.py',
                'eval/integrated_dev.py','eval/official.py','eval/rewrite_recovery.py','eval/dev_gate.py','eval/run_eval.py',
                'eval/record_demos.py','eval/review_sheet.py','eval/freeze_manifest.py','eval/validate_gold.py',
                'Makefile','requirements.txt']
        baseline=match.group(1)
        amendment=Path('eval/results/FREEZE_AMENDMENT.md')
        if amendment.is_file():
            content=amendment.read_text(encoding='utf8')
            original=re.search(r'^Original freeze: ([0-9a-f]{40})$',content,re.MULTILINE)
            repair=re.search(r'^Repair commit: ([0-9a-f]{40})$',content,re.MULTILINE)
            if not original or not repair or original.group(1)!=freeze_commit:
                raise RuntimeError('Invalid freeze amendment identity')
            subprocess.run(['git','merge-base','--is-ancestor',baseline,freeze_commit],check=True,capture_output=True)
            subprocess.run(['git','merge-base','--is-ancestor',freeze_commit,repair.group(1)],check=True,capture_output=True)
            subprocess.run(['git','merge-base','--is-ancestor',repair.group(1),'HEAD'],check=True,capture_output=True)
            amendment_commit=subprocess.check_output(['git','log','-1','--format=%H','--',str(amendment)],text=True).strip()
            if not amendment_commit or amendment_commit==repair.group(1):raise RuntimeError('Amendment must be committed after repair')
            subprocess.run(['git','merge-base','--is-ancestor',repair.group(1),amendment_commit],check=True,capture_output=True)
            allowed={'eval/official.py','eval/integrated_dev.py','eval/rewrite_recovery.py'}
            changed=set(subprocess.check_output(['git','diff','--name-only',freeze_commit,repair.group(1),'--',*frozen],text=True).splitlines())
            if changed-allowed:raise RuntimeError('Amendment includes unauthorized frozen changes')
            if subprocess.run(['git','status','--porcelain','--',str(amendment)],capture_output=True,text=True).stdout.strip():
                raise RuntimeError('Freeze amendment has uncommitted changes')
            baseline=repair.group(1)
        if subprocess.run(['git','diff','--quiet',baseline,'HEAD','--',*frozen],capture_output=True).returncode:
            raise RuntimeError('Frozen implementation or data differs from the implementation commit')
        if subprocess.check_output(['git','status','--porcelain','--',*frozen],text=True).strip():
            raise RuntimeError('Frozen implementation or data has uncommitted changes')
        status=subprocess.check_output(['git','status','--porcelain','--',str(path)],text=True)
        if status.strip():raise RuntimeError('FREEZE.md has uncommitted changes')
    except (subprocess.CalledProcessError,FileNotFoundError) as exc:
        raise RuntimeError('A committed FREEZE.md is required before live recording') from exc


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--split',choices=('dev','test'),required=True)
    p.add_argument('--rows',nargs='+',choices=('A','B','B-offline'),default=['A','B','B-offline'])
    p.add_argument('--live',action='store_true');p.add_argument('--output',required=True)
    p.add_argument('--rewrite-recovery',help='Explicit retrospective recovery manifest (test replay only)')
    args=p.parse_args();path=Path(args.output)
    if args.rewrite_recovery and (args.live or args.split!='test'):
        p.error('Retrospective recovery is permitted only for test replay')
    if path.exists():p.error('Output already exists; choose a new file')
    if args.live:check_freeze()
    elif args.split=='test':
        freeze=Path('eval/results/FREEZE.md')
        if not freeze.is_file() or 'Implementation commit: PENDING' in freeze.read_text(encoding='utf8'):
            raise RuntimeError('A completed freeze manifest is required before held-out replay')
    from app.generation.gemini import GeminiTransport
    from app.retrieval.dense import open_local_baseline
    settings=load_settings();transport=GeminiTransport(settings['api_key']) if args.live else None
    if settings['model']!='gemini-3.5-flash-lite':raise ValueError('Configured model differs from the frozen model')
    rewrite_dir='cache/rewrite_dev_v2' if args.split=='dev' else 'cache/official_test_rewrites'
    answer_dir='cache/answer_grounding_v3_dev' if args.split=='dev' else 'cache/official_test_answers'
    recovery=None
    if args.rewrite_recovery:
        recovery=json.loads(Path(args.rewrite_recovery).read_text(encoding='utf8'))
        if recovery != derive_recovery('eval/results/official_test_live.json',rewrite_dir):
            raise ValueError('Recovery manifest does not match its live report and response records')
    rewrites=RewriteEventCache(LLMCache(rewrite_dir,replay=not args.live,transport=transport),rewrite_dir+'_failures',recovery)
    answers=LLMCache(answer_dir,replay=not args.live,transport=transport)
    questions=[q for q in load_gold('eval/gold') if q['split']==args.split]
    retriever=open_local_baseline(Path.cwd())
    try:
        retriever.retrieve('warmup',5)
        result=evaluate(questions,retriever,rewrites,answers,settings['model'],modes=args.rows,prompt_version=3,
                        threshold=DEFAULT_RETRIEVAL_THRESHOLD,expected_split=args.split,require_recorded=True)
    finally:retriever.close()
    for row in result:
        result[row]['quality_slices']=quality(result[row]['questions'])
        result[row]['latency_kind']='recording (includes live calls and cache hits)' if args.live else 'offline replay'
        result[row]['latency_by_source']={}
        for stage in ('rewrite','generate'):
            sources={x['response']['source'] if stage=='generate' else x['rewrite_source'] for x in result[row]['questions']}
            for source in sources:
                vals=[x['latency_ms'][stage] for x in result[row]['questions'] if (x['response']['source'] if stage=='generate' else x['rewrite_source'])==source]
                if vals:result[row]['latency_by_source'][stage+':'+source]={'n':len(vals),'p50_ms':percentile(vals,.5),'p95_ms':percentile(vals,.95)}
    freeze_path=Path('eval/results/FREEZE.md')
    try:freeze_commit=subprocess.check_output(['git','log','-1','--format=%H','--',str(freeze_path)],text=True,stderr=subprocess.DEVNULL).strip() or None
    except (OSError,subprocess.CalledProcessError):freeze_commit=None
    payload={'split':args.split,'model':settings['model'],'generator':'V3 Gemini for all rows',
             'freeze_commit':freeze_commit,'freeze_sha256':hashlib.sha256(freeze_path.read_bytes()).hexdigest() if freeze_path.exists() else None,
             'bootstrap':{'method':'question-level percentile','samples':SAMPLES,'seed':SEED,'confidence':.95},
             'recording_mode':'live' if args.live else 'replay','rows':result}
    if recovery is not None:
        payload['rewrite_recovery']={'kind':'retrospective_from_live_report','live_report_sha256':recovery['live_report_sha256'],
                                     'amendment':'uncommitted; pending human review'}
    path.parent.mkdir(parents=True,exist_ok=True);path.write_text(json.dumps(payload,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print('Completed',args.split,'rows',', '.join(args.rows),'with common V3 generator')


if __name__=='__main__':main()
