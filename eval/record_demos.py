"""Record or replay three fixed real-session conversations using ChatService."""
import argparse
import json
from pathlib import Path

from app.conversation.chat import ChatService
from app.generation.cache import LLMCache
from app.generation.config import load_settings
from eval.official import check_freeze

EXAMPLES=[
 ('power',['Which official power supply should I get for a Pi 5?','What about the Pi 4 Model B?']),
 ('camera',['which sensor do the newer Camera Module 2 boards use?','what sensor did the older ones use before the change?']),
 ('memory',['what RAM sizes can I buy the CM5 in?','and the onboard storage choices?'])]


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--live',action='store_true');parser.add_argument('--output',required=True)
    args=parser.parse_args();path=Path(args.output)
    if path.exists():parser.error('Output exists; choose a new path')
    if args.live:check_freeze()
    from app.generation.gemini import GeminiTransport
    from app.retrieval.dense import open_local_baseline
    settings=load_settings();transport=GeminiTransport(settings['api_key']) if args.live else None
    if settings['model']!='gemini-3.5-flash-lite':raise ValueError('Configured model differs from the frozen model')
    rewrite=LLMCache('cache/demo_rewrites',replay=not args.live,transport=transport)
    answer=LLMCache('cache/demo_answers',replay=not args.live,transport=transport)
    retriever=open_local_baseline(Path.cwd());service=ChatService(retriever,rewrite,answer,settings['model'])
    try:
        records=[]
        for sid,questions in EXAMPLES:
            turns=[]
            for q in questions:
                response=service.chat(sid,q,'rewrite','live' if args.live else 'replay')
                if response.get('source') in ('extractive','retrieval_error') or response.get('rewrite_fallback_reason'):
                    raise RuntimeError('Demo recording failed; no fallback may be silently substituted')
                turns.append({'question':q,'response':response})
            records.append({'session':sid,'turns':turns})
    finally:retriever.close()
    path.write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print('Recorded' if args.live else 'Replayed',len(records),'real-session conversations')


if __name__=='__main__':main()
