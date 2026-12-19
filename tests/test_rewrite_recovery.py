import json
from pathlib import Path
import tempfile
import unittest

from app.conversation.rewrite import rewrite_query
from app.generation.cache import LLMCache, ReplayCacheMiss, cache_key
from eval.rewrite_recovery import RewriteEventCache
from eval.integrated_dev import evaluate
from unittest.mock import patch


class RewriteRecoveryTest(unittest.TestCase):
    def test_live_failure_recorded_and_replayed_without_transport(self):
        with tempfile.TemporaryDirectory() as d:
            def fail(*args): raise TimeoutError('private detail')
            live = RewriteEventCache(LLMCache(Path(d)/'responses', replay=False, transport=fail), Path(d)/'events')
            history = [{'q':'Which device?', 'a':'Device One'}]
            first = rewrite_query('What about it?', history, live, 'model')
            self.assertEqual((first.source,first.fallback_reason),('original_fallback','rewrite_unavailable'))
            files=list((Path(d)/'events').glob('*.json'))
            self.assertEqual(len(files),1)
            self.assertNotIn('private detail',files[0].read_text())
            self.assertFalse((Path(d)/'responses').exists())
            replay = RewriteEventCache(LLMCache(Path(d)/'responses', replay=True, transport=lambda *args:self.fail('network')),Path(d)/'events')
            self.assertEqual(rewrite_query('What about it?',history,replay,'model'),first)
            with self.assertRaises(ReplayCacheMiss):rewrite_query('Another?',history,replay,'model')

    def test_success_and_malformed_cached_responses_are_distinct(self):
        with tempfile.TemporaryDirectory() as d:
            history=[{'q':'Previous?', 'a':'Yes'}]
            base=LLMCache(Path(d)/'responses',replay=False,transport=lambda *a:'Good query')
            wrapped=RewriteEventCache(base,Path(d)/'events')
            self.assertEqual(rewrite_query('Next?',history,wrapped,'model').query,'Good query')
            malformed=RewriteEventCache(LLMCache(Path(d)/'responses',replay=False,transport=lambda *a:'{bad}'),Path(d)/'events')
            self.assertEqual(rewrite_query('Malformed?',history,malformed,'model').fallback_reason,'malformed_rewrite')
            replay=RewriteEventCache(LLMCache(Path(d)/'responses',replay=True),Path(d)/'events')
            self.assertEqual(rewrite_query('Malformed?',history,replay,'model').fallback_reason,'malformed_rewrite')
            self.assertFalse((Path(d)/'events').exists())

    def test_event_identity_and_conflicts_fail_closed(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); events=root/'events';events.mkdir()
            key=cache_key('model',{},'prompt')
            (events/(key+'.json')).write_text(json.dumps({'key':'wrong','kind':'rewrite_unavailable','provenance':'live_capture'}))
            wrapped=RewriteEventCache(LLMCache(root/'responses',replay=True),events)
            with self.assertRaisesRegex(ValueError,'Invalid or conflicting'):wrapped.call('model',{},'prompt')

    def test_unrecordable_live_failure_is_not_silently_fallback(self):
        with tempfile.TemporaryDirectory() as d:
            target=Path(d)/'not_a_directory';target.write_text('x')
            def fail(*args): raise TimeoutError()
            wrapped=RewriteEventCache(LLMCache(Path(d)/'responses',replay=False,transport=fail),target)
            with self.assertRaisesRegex(RuntimeError,'Cannot record'):
                rewrite_query('Next?',[{'q':'Earlier','a':'Yes'}],wrapped,'model')

    def test_official_evaluation_replays_failed_rewrite(self):
        class Retriever:
            def retrieve(self, query, k):
                return {'chunks':[{'chunk_id':'d:s:001','doc':'d','url':'https://example.test',
                    'heading_path':['d'],'text':'Evidence 5 V','score':.9}], 'latency_ms':{'embed':0,'search':0}}
        q={'question_id':'synthetic','split':'dev','question':'What about it?', 'answerable':True,
           'tags':['follow-up'],'gold_history':[{'q':'Device?', 'a':'One'}],
           'expected_facts':[['5 V']],'evidence_snippets':['Evidence 5 V']}
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            def fail(*args):raise TimeoutError()
            rewrites=RewriteEventCache(LLMCache(root/'rw',False,fail),root/'events')
            answers=LLMCache(root/'answers',False,lambda *a:json.dumps({'outcome':'answer','answer':'5 V [1]','missing':None}))
            live=evaluate([q],Retriever(),rewrites,answers,'model',modes=('B',),prompt_version=3,require_recorded=True)
            rewrites=RewriteEventCache(LLMCache(root/'rw',True,lambda *a:self.fail('network')),root/'events')
            answers=LLMCache(root/'answers',True,lambda *a:self.fail('network'))
            replay=evaluate([q],Retriever(),rewrites,answers,'model',modes=('B',),prompt_version=3,require_recorded=True)
            a=live['B']['questions'][0];b=replay['B']['questions'][0]
            self.assertEqual((a['query'],a['rewrite_source'],a['response']['answer'],a['retrieval']),
                             (b['query'],b['rewrite_source'],b['response']['answer'],b['retrieval']))

    def test_official_answer_guard_sanitizes_failure_detail(self):
        q={'question_id':'synthetic','split':'dev','question':'Question?', 'answerable':True,
           'tags':[], 'expected_facts':[['fact']], 'evidence_snippets':['fact']}
        class Retriever:
            def retrieve(self, query, k):return {'chunks':[],'latency_ms':{'embed':0,'search':0}}
        fallback={'source':'extractive','fallback_reason':'llm_unavailable','failure_detail':'secret'}
        with patch('eval.integrated_dev.answer_question',return_value=fallback):
            with self.assertRaisesRegex(RuntimeError,r'llm_unavailable \(unavailable\)'):
                evaluate([q],Retriever(),None,None,'model',modes=('A',),require_recorded=True)
