"""Generation evaluation keeps gold facts out of prompts and signals separate."""
import json
import unittest
from eval.generation_eval import evaluate_generation


class FakeCache:
    replay=True
    def __init__(self):self.prompts=[]
    def call(self,model,params,prompt):
        self.prompts.append(prompt)
        return json.dumps({'outcome':'answer','answer':'5 V [1]','missing':None})


class GenerationEvalTest(unittest.TestCase):
    def test_gold_facts_are_scored_after_generation_not_sent_to_model(self):
        gold=[{'question_id':'Q1','question':'What voltage?','answerable':True,'expected_facts':[['5 V','secret gold']],
               'evidence_snippets':['secret snippet'], 'split':'dev'}]
        cache=FakeCache()
        retrieval=lambda query,k:{'chunks':[{'chunk_id':'fake:sec:001','doc':'Fake','url':'https://example.test','heading_path':['Fake'],'text':'Voltage is 5 V.','score':0.7}]}
        report=evaluate_generation(gold,retrieval,cache,'model')
        self.assertNotIn('secret gold',cache.prompts[0]);self.assertNotIn('secret snippet',cache.prompts[0])
        self.assertEqual(report['answer_correctness']['mean_expected_fact_coverage'],1)
        self.assertEqual(report['citation_validity']['responses_with_invalid_citations'],0)
        self.assertEqual(report['citation_validity']['responses_with_valid_citations'],1)
        self.assertEqual(report['questions'][0]['retrieved'][0]['chunk_id'],'fake:sec:001')
        self.assertIsNone(report['citation_support'])

    def test_retrieval_errors_are_not_scored_as_abstentions(self):
        gold=[{'question_id':'Q1','question':'What?','answerable':False,'expected_facts':[],'split':'dev'}]
        def failed(query,k):raise RuntimeError('search failed')
        report=evaluate_generation(gold,failed,None,'model')
        self.assertEqual(report['retrieval_errors'],1)
        self.assertEqual(report['abstention']['predicted'],0)
        self.assertIsNone(report['abstention']['recall'])
