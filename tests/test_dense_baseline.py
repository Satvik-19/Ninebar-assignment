"""Dense baseline accepts only the original question and an explicit k."""
import unittest
from types import SimpleNamespace
from app.retrieval.dense import DenseRetriever


class DenseBaselineTest(unittest.TestCase):
    def test_original_question_order_and_k_without_llm(self):
        class Embedder:
            def __init__(self):self.inputs=[]
            def embed(self,inputs):
                self.inputs.append(inputs)
                return iter([[0.2,0.8]])
        class Store:
            def __init__(self):self.calls=[]
            def search(self,vec,k,filters=None):
                self.calls.append((list(vec),k,filters))
                return [SimpleNamespace(payload={'chunk_id':'B','text':'second'},score=0.9),
                        SimpleNamespace(payload={'chunk_id':'A','text':'first'},score=0.8)]
        embedder=Embedder();store=Store();retriever=DenseRetriever(embedder,store)
        response=retriever.retrieve('  What about Pi 5?  ',2)
        self.assertEqual(embedder.inputs,[['  What about Pi 5?  ']])
        self.assertEqual(store.calls,[([0.2,0.8],2,None)])
        self.assertEqual([c['chunk_id'] for c in response['chunks']],['B','A'])
        self.assertEqual(set(response['latency_ms']),{'embed','search'})
        self.assertTrue(all(t>=0 for t in response['latency_ms'].values()))

    def test_k_limits_results(self):
        embedder=SimpleNamespace(embed=lambda inputs:iter([[1.0]]))
        store=SimpleNamespace(search=lambda vec,k,filters=None:[SimpleNamespace(payload={'chunk_id':str(i),'text':str(i)},score=1.0) for i in range(5)])
        self.assertEqual(len(DenseRetriever(embedder,store).retrieve('query',2)['chunks']),2)

    def test_row_a_runs_tiny_fixture_without_gold_or_llm_dependencies(self):
        import tempfile
        from pathlib import Path
        from eval.run_eval import run_row
        question={'question_id':'Q1','conversation_id':'C1','turn':1,'split':'dev','tags':['factual'],
                  'question':'Which supply?', 'answerable':True,'evidence_snippets':['5V']}
        embedder=SimpleNamespace(embed=lambda inputs:iter([[1.0]]))
        store=SimpleNamespace(search=lambda vec,k,filters=None:[SimpleNamespace(payload={'chunk_id':'fake:power:001','text':'Pi 5 uses 5V'},score=1.0)])
        with tempfile.TemporaryDirectory() as directory:
            result=run_row([question],DenseRetriever(embedder,store).retrieve,'A-fixture',Path(directory),bootstrap_samples=20)
            self.assertEqual(result['summary']['overall']['recall@5']['mean'],1.0)
            self.assertEqual(result['questions'][0]['retrieved_chunk_ids'],['fake:power:001'])
