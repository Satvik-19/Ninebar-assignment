"""Synthetic non-gold diagnostic conversations for rewrite prompt v2."""
import argparse
import json
from pathlib import Path

from app.conversation.rewrite import rewrite_query
from app.generation.cache import LLMCache
from app.generation.config import load_settings


CASES = [
    {'id':'same_model_revision', 'history':[{'q':'Which sensor is in newer AuroraCam 2 boards?', 'a':'Sensor X.'}],
     'question':'What sensor did older boards use before that change?'},
    {'id':'explicit_new_generation', 'history':[{'q':'What connector does the AuroraCam 2 use?', 'a':'Connector X.'}],
     'question':'What connector does the AuroraCam 3 use?'},
    {'id':'self_contained', 'history':[{'q':'What connector does the AuroraCam 2 use?', 'a':'Connector X.'}],
     'question':'What is the field of view of the AuroraCam 3?'},
    {'id':'topic_switch', 'history':[{'q':'How do I attach the AuroraCam 2?', 'a':'Use a cable.'}],
     'question':'How do I configure a wireless network?'},
    {'id':'ambiguous', 'history':[{'q':'Compare the AuroraCam 2 and BorealisCam 3.', 'a':'Both support video.'}],
     'question':'How much does it weigh?'},
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--live', action='store_true')
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    if Path(args.output).exists():
        parser.error('Output already exists; choose a new path')
    from app.generation.gemini import GeminiTransport
    settings = load_settings()
    transport = GeminiTransport(settings['api_key']) if args.live else None
    cache = LLMCache('cache/rewrite_diagnostics_v2', replay=not args.live, transport=transport)
    out = []
    for case in CASES:
        result = rewrite_query(case['question'], case['history'], cache, settings['model'], prompt_version=2)
        if result.fallback_reason:
            raise RuntimeError('Diagnostic rewrite failed: ' + case['id'] + ' ' + result.fallback_reason)
        out.append({**case, 'rewrite':result.query, 'source':result.source})
    Path(args.output).write_text(json.dumps(out, ensure_ascii=False, indent=2)+'\n', encoding='utf8')
    print('Synthetic diagnostic rewrites:',len(out))


if __name__ == '__main__':
    main()
