import tempfile
import unittest

from app.conversation.row_b import retrieve_row_b
from app.generation.cache import LLMCache
from eval.row_b_dev import evaluate


class RowBTest(unittest.TestCase):
    def test_retrieval_uses_rewrite_and_keeps_original(self):
        class Retriever:
            def retrieve(self, query, k):
                return {'chunks': [{'chunk_id': 'p:s:001', 'text': query}],
                        'latency_ms': {'embed': 1, 'search': 2}}
        with tempfile.TemporaryDirectory() as directory:
            cache = LLMCache(directory, replay=False, transport=lambda *a: 'Which cable for device B?')
            result = retrieve_row_b('What about B?', [{'q': 'Which cable for A?', 'a': 'A cable'}], Retriever(), cache, 'model')
            self.assertEqual(result['question'], 'What about B?')
            self.assertEqual(result['chunks'][0]['text'], 'Which cable for device B?')
            self.assertEqual(result['rewrite_source'], 'rewrite_live')

    def test_failed_rewrite_uses_raw_query_and_propagates_retrieval_errors(self):
        class Retriever:
            def retrieve(self, query, k):
                if query == 'fail': raise RuntimeError('retrieval failed')
                return {'chunks': [{'chunk_id': 'p:s:001', 'text': query}], 'latency_ms': {'embed': 0, 'search': 0}}
        def timeout(*args): raise TimeoutError()
        with tempfile.TemporaryDirectory() as directory:
            cache = LLMCache(directory, replay=False, transport=timeout)
            result = retrieve_row_b('What about it?', [{'q':'What is A?', 'a':'A'}], Retriever(), cache, 'model')
            self.assertEqual(result['chunks'][0]['text'], 'What about it?')
            self.assertEqual(result['fallback_reason'], 'rewrite_unavailable')
            with self.assertRaisesRegex(RuntimeError, 'retrieval failed'):
                retrieve_row_b('fail', [], Retriever(), cache, 'model')

    def test_dev_runner_never_passes_current_gold_to_rewriter_and_rejects_test(self):
        class Retriever:
            def retrieve(self, query, k):
                return {'chunks': [{'chunk_id':'p:s:001', 'text':'gold evidence'}], 'latency_ms': {'embed':0, 'search':0}}
        question = {'question_id':'dev1', 'split':'dev', 'question':'What about B?', 'answerable':True,
                    'tags':['follow-up'], 'gold_history':[{'q':'What about A?', 'a':'Prior response'}],
                    'evidence_snippets':['gold evidence'], 'expected_facts':[['secret expected']]}
        baseline = {'questions':[{'question_id':'dev1', 'split':'dev', 'retrieved_chunk_ids':[],
                    'metrics':{'recall@3':0, 'recall@5':0, 'mrr':0, 'hit@1':0}}]}
        with tempfile.TemporaryDirectory() as directory:
            prompts = []
            cache = LLMCache(directory, replay=False, transport=lambda m,p,text: (prompts.append(text) or 'What about device B?'))
            result = evaluate([question], Retriever(), cache, 'model', baseline)
            self.assertEqual(result['row_b']['overall']['recall@5']['mean'], 1)
            self.assertNotIn('gold evidence', prompts[0])
            self.assertNotIn('secret expected', prompts[0])
            self.assertIn('Prior response', prompts[0])
            with self.assertRaisesRegex(ValueError, 'dev'):
                evaluate([{**question, 'split':'test'}], Retriever(), cache, 'model', baseline)

    def test_offline_runner_needs_no_cache_or_model(self):
        class Retriever:
            def retrieve(self, query, k):
                return {'chunks':[{'chunk_id':'p:s:001', 'text':'evidence'}], 'latency_ms':{'embed':0, 'search':0}}
        question = {'question_id':'d', 'split':'dev', 'question':'How wide is it?', 'answerable':True,
                    'tags':['follow-up'], 'gold_history':[{'q':'How tall is device A?', 'a':'A value'}],
                    'evidence_snippets':['evidence']}
        baseline = {'questions':[{'question_id':'d', 'split':'dev', 'retrieved_chunk_ids':[],
                    'metrics':{'recall@3':0, 'recall@5':0, 'mrr':0, 'hit@1':0}}]}
        result = evaluate([question], Retriever(), None, None, baseline, offline=True)
        self.assertEqual(result['questions'][0]['rewrite'], 'How wide is device A?')
        self.assertEqual(result['questions'][0]['rewrite_source'], 'rule_resolved')
