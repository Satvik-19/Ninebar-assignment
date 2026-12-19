import json
import tempfile
import unittest
from pathlib import Path

from app.generation.cache import LLMCache,ReplayCacheMiss
from eval.integrated_dev import evaluate
from eval.official import quality,check_freeze
from eval.review_sheet import make_sheet


class Retriever:
    def retrieve(self,query,k):
        return {'chunks':[{'chunk_id':'doc:section:001','doc':'Doc','url':'https://example.test',
             'heading_path':['Doc'],'text':'Doc\n\nDevice A has 5 V.','score':0.9}],
             'latency_ms':{'embed':1,'search':1}}


class OfficialTest(unittest.TestCase):
    def test_all_rows_use_same_generator_and_replay_without_transport(self):
        q={'question_id':'S1','split':'dev','question':'What voltage for device A?','answerable':True,
           'tags':['factual'],'gold_history':[],'expected_facts':[['5 V']],'evidence_snippets':['Device A has 5 V.']}
        calls=[]
        with tempfile.TemporaryDirectory() as d:
            cache=LLMCache(d,replay=False,transport=lambda m,p,t:(calls.append(t) or json.dumps({'outcome':'answer','answer':'5 V [1]','missing':None})))
            result=evaluate([q],Retriever(),None,cache,'model',modes=('A','B','B-offline'),prompt_version=3,require_recorded=True)
            self.assertEqual(len(calls),1)
            self.assertTrue(all(result[row]['questions'][0]['response']['answer']=='5 V [1]' for row in result))
            replay=LLMCache(d,replay=True,transport=lambda *a:self.fail('network'))
            self.assertEqual(evaluate([q],Retriever(),None,replay,'model',modes=('A',),prompt_version=3,require_recorded=True)['A']['answer_fact_coverage']['mean'],1)
            with self.assertRaises(ReplayCacheMiss):evaluate([{**q,'question':'Unknown?'}],Retriever(),None,replay,'model',modes=('A',),prompt_version=3,require_recorded=True)
            self.assertEqual(quality(result['A']['questions'])['overall']['citation_validity']['valid'],1)
            test_result=evaluate([{**q,'split':'test'}],Retriever(),None,replay,'model',modes=('A',),prompt_version=3,expected_split='test',require_recorded=True)
            self.assertEqual(test_result['A']['retrieval']['slices']['split:test']['n'],1)

    def test_review_sheet_includes_all_unanswerable_and_blank_fields(self):
        chunks=[{'chunk_id':'d:s:001','text':'Evidence'}]
        def item(qid,answerable):return {'question_id':qid,'question':'Question','answerable':answerable,'history':[],
            'query':'Query','retrieved':chunks,'response':{'outcome':'answer','answer':'Text [1]',
            'citations':[{'marker':'[1]','chunk_id':'d:s:001','url':'https://example.test'}]}}
        report={'split':'dev','rows':{'A':{'questions':[item('U',False),item('A',True)]}}}
        sheet=make_sheet(report)
        self.assertIn('A — U',sheet);self.assertIn('A — A',sheet);self.assertIn('Evidence',sheet)
        self.assertIn('Claim support (full / partial / unsupported / contradicted / uncertain): [ ]',sheet)

    def test_missing_field_is_not_counted_as_an_answer_fact(self):
        q={'question_id':'S1','split':'dev','question':'Voltage?','answerable':True,'tags':['factual'],
           'gold_history':[],'expected_facts':[['5 V']],'evidence_snippets':['Device A has 5 V.']}
        with tempfile.TemporaryDirectory() as d:
            cache=LLMCache(d,replay=False,transport=lambda *a:json.dumps({'outcome':'partial','answer':'A device [1]','missing':'5 V'}))
            result=evaluate([q],Retriever(),None,cache,'model',modes=('A',),prompt_version=3,require_recorded=True)
            self.assertEqual(result['A']['answer_fact_coverage']['mean'],0)

    def test_pending_freeze_blocks_live_recording(self):
        from unittest.mock import patch
        with patch('eval.official.Path') as path:
            path.return_value.is_file.return_value=False
            with self.assertRaisesRegex(RuntimeError,'FREEZE|freeze'):check_freeze()

    def test_sampling_selects_individual_answers_not_questions(self):
        def item(qid,answerable):return {'question_id':qid,'question':'Q','answerable':answerable,'history':[],
            'query':'Q','retrieved':[],'response':{'outcome':'abstain','answer':'No','citations':[]}}
        questions=[item('U',False)]+[item('Q'+str(i),True) for i in range(20)]
        report={'split':'dev+test','rows':{row:{'questions':questions} for row in ('A','B','B-offline')}}
        sheet=make_sheet(report)
        self.assertEqual(sheet.count('## '),18)  # Three unanswerable answers and 15 sampled answers.
        self.assertEqual(sheet.count(' — U\n'),3)
        self.assertEqual(sheet,make_sheet(report))
