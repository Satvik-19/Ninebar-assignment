"""Exercise the runner only against a local synthetic retrieval row."""
import tempfile
import unittest
from pathlib import Path
from eval.run_eval import run_row


class RunnerTest(unittest.TestCase):
    def test_fake_row_writes_results_and_preserves_question(self):
        q={'question_id':'Q1','conversation_id':'C1','turn':1,'split':'dev','tags':['factual'],
           'question':'literal follow-up?', 'answerable':True,'evidence_snippets':['evidence']}
        seen=[]
        def fake_row(query,k):
            seen.append((query,k))
            return {'chunks':[{'chunk_id':'page:section:001','text':'evidence'}], 'latency_ms':{'embed':0.1,'search':0.2}}
        with tempfile.TemporaryDirectory() as directory:
            result=run_row([q],fake_row,'fixture',Path(directory),bootstrap_samples=30)
            self.assertEqual(seen,[('literal follow-up?',5)])
            self.assertEqual(result['summary']['overall']['recall@5']['mean'],1)
            self.assertTrue((Path(directory)/'fixture.json').is_file())
            self.assertTrue((Path(directory)/'fixture.md').is_file())
