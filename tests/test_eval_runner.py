"""Exercise the runner only against a local synthetic retrieval row."""
import tempfile
import unittest
from pathlib import Path
from eval.run_eval import failure_report, run_row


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
            self.assertIn('total',result['latency_ms'])
            self.assertIn('split:dev',(Path(directory)/'fixture.md').read_text(encoding='utf-8'))

    def test_failure_report_selects_five_followups_and_two_standalone_misses(self):
        questions=[];details=[]
        for group,number in [('follow-up',5),('standalone',2)]:
            for i in range(number):
                qid=group+str(i);tags=['follow-up'] if group=='follow-up' else ['factual']
                questions.append({'question_id':qid,'question':'question '+qid,'tags':tags,'evidence_snippets':['evidence']})
                details.append({'question_id':qid,'metrics':{'recall@5':0 if i==0 else 1,'mrr':0.5,'hit@1':0},'retrieved':[{'chunk_id':'fake:top:001','heading_path':['Fake','Section']}]})
        report=failure_report(questions,details,[{'id':'fake:gold:001','page':'fake','text':'Fake > Gold\n\nevidence'}])
        self.assertEqual(report.count('### '),7)
        self.assertIn('fake:top:001 | Fake > Section',report)
        self.assertIn('fake:gold:001 | Fake > Gold',report)
