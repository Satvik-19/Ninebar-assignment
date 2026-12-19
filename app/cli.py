"""Run the local chat service or a terminal chat without requiring an API key."""
import argparse
from pathlib import Path


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--serve',action='store_true')
    parser.add_argument('--host',default='127.0.0.1')
    args=parser.parse_args()
    if args.serve:
        import uvicorn
        uvicorn.run('app.api.server:app',host=args.host,port=8000)
        return
    from app.conversation.chat import ChatService
    from app.retrieval.dense import open_local_baseline
    retriever=open_local_baseline(Path.cwd());service=ChatService(retriever)
    try:
        while True:
            try: question=input('You: ').strip()
            except (EOFError,KeyboardInterrupt):break
            if not question or question.lower() in ('quit','exit'):break
            result=service.chat('terminal',question)
            print(result['outcome']+': '+result['answer'])
            for c in result['citations']:print(c['marker'],c['chunk_id'],c['url'])
    finally:retriever.close()


if __name__=='__main__':main()
