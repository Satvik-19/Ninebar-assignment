"""Typed rewrite-failure recordings and evidence-derived retrospective recovery."""
import hashlib
import json
from pathlib import Path

from app.conversation.rewrite import PARAMS, PROMPT_V2
from app.generation.cache import LLMCache, ReplayCacheMiss, cache_key


def rewrite_key(model, question, history):
    turns = [{'q': t['q'], 'a': t['a']} for t in history[-4:]]
    data = json.dumps({'history': turns, 'question': question}, ensure_ascii=False, separators=(',', ':'))
    return cache_key(model, PARAMS, PROMPT_V2 + '\nCONVERSATION DATA: ' + data)


def derive_recovery(report_path, cache_dir):
    """Derive fallback identities without inferring the original exception or HTTP status."""
    raw = Path(report_path).read_bytes()
    report = json.loads(raw)
    if report.get('split') != 'test' or report.get('recording_mode') != 'live' or report.get('model') != 'gemini-3.5-flash-lite':
        raise ValueError('Unexpected live report provenance')
    frozen = Path('eval/results/FREEZE.md').read_bytes()
    if report.get('freeze_sha256') != hashlib.sha256(frozen).hexdigest():
        raise ValueError('Report does not match original freeze manifest')
    cache = LLMCache(cache_dir, replay=True)
    events = []
    for item in report['rows']['B']['questions']:
        if item['rewrite_source'] not in ('rewrite_live', 'rewrite_cached', 'original_fallback'):
            continue
        key = rewrite_key(report['model'], item['question'], item['history'])
        file = Path(cache_dir) / (key + '.json')
        if item['rewrite_source'] == 'original_fallback':
            if item['query'] != item['question']:
                raise ValueError('Fallback query differs from original question')
            if file.exists():
                # Validate and classify the existing actual model response; never replace it.
                record = json.loads(file.read_text(encoding='utf8'))
                raw_response = cache.call(record['model'], record['params'], record['prompt'])
                malformed = not raw_response.strip() or '\n' in raw_response.strip() or raw_response.strip().startswith(('```', '{', '[')) or len(raw_response.strip()) > 1024
                if record['key'] != key or not malformed:
                    raise ValueError('Fallback response is not a matching malformed recording')
            else:
                events.append({'key': key, 'question_id': item['question_id'], 'kind': 'rewrite_unavailable',
                               'provenance': 'retrospective_from_live_report', 'original_failure_detail': None})
        else:
            if not file.exists():
                raise ValueError('Successful rewrite recording is missing: ' + key)
            record = json.loads(file.read_text(encoding='utf8'))
            response = cache.call(record['model'], record['params'], record['prompt'])
            if record['key'] != key or response.strip() != item['query']:
                raise ValueError('Successful rewrite recording differs from live report')
    if len({x['key'] for x in events}) != len(events):
        raise ValueError('Duplicate retrospective failure identity')
    return {'schema': 'rewrite-recovery-v1', 'live_report_sha256': hashlib.sha256(raw).hexdigest(),
            'freeze_sha256': report['freeze_sha256'], 'events': events}


class RewriteEventCache:
    """Keep failure events separate from actual LLM response cache entries."""
    def __init__(self, base, event_dir, recovery=None):
        self.base = base
        self.replay = base.replay
        self.event_dir = Path(event_dir)
        self.recovery = {x['key']: x for x in (recovery or {}).get('events', [])}
        self.last_was_cache_hit = False

    def call(self, model, params, prompt):
        key = cache_key(model, params, prompt)
        event_path = self.event_dir / (key + '.json')
        response_path = self.base.directory / (key + '.json')
        event = json.loads(event_path.read_text(encoding='utf8')) if event_path.exists() else self.recovery.get(key)
        if event is not None:
            if (event.get('key') != key or event.get('kind') != 'rewrite_unavailable' or
                event.get('provenance') not in ('live_capture', 'retrospective_from_live_report') or response_path.exists()):
                raise ValueError('Invalid or conflicting rewrite failure event: ' + key)
            if not self.replay:
                raise RuntimeError('Existing rewrite failure event requires explicit replay: ' + key)
            raise ConnectionError('Recorded rewrite unavailable: ' + key)
        try:
            result = self.base.call(model, params, prompt)
            self.last_was_cache_hit = self.base.last_was_cache_hit
            return result
        except ReplayCacheMiss:
            raise
        except (TimeoutError, ConnectionError, OSError) as exc:
            if self.replay:
                raise
            record = {'key': key, 'kind': 'rewrite_unavailable', 'provenance': 'live_capture'}
            try:
                self.event_dir.mkdir(parents=True, exist_ok=True)
                with event_path.open('x', encoding='utf8') as out:
                    json.dump(record, out, sort_keys=True, indent=2)
                    out.write('\n')
            except OSError as write_error:
                raise RuntimeError('Cannot record rewrite failure event: ' + key) from write_error
            raise exc


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description='Derive retrospective rewrite fallback identities from the preserved live report')
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    target = Path(args.output)
    manifest = derive_recovery('eval/results/official_test_live.json', 'cache/official_test_rewrites')
    with target.open('x', encoding='utf8') as out:
        json.dump(manifest, out, indent=2, sort_keys=True)
        out.write('\n')
    print('Derived', len(manifest['events']), 'retrospective fallback events; original failure details unknown')
