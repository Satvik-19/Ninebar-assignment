"""Gold validation uses synthetic chunks and never writes question files."""
import unittest
from eval.validate_gold import validate_questions


def question(**changes):
    row={'question_id':'Q1','conversation_id':'C1','turn':1,'split':'dev','tags':['factual'],
         'question':'What?', 'answerable':True,'evidence_snippets':['red wire'],
         'expected_facts':[['red']], 'gold_history':[], 'notes':'', 'absent_probes':[]}
    row.update(changes)
    return row


class GoldValidationTest(unittest.TestCase):
    def test_valid_snippet_counts_and_page_summary(self):
        result=validate_questions([question()],[{'id':'x','page':'a','text':'The RED   wire.'}])
        self.assertEqual(result['errors'],[])
        self.assertEqual(result['snippets'][0]['matches'],1)
        self.assertEqual(result['summary']['evidence_per_page'],{'a':1})

    def test_duplicate_missing_and_cross_boundary_are_errors(self):
        chunks=[{'id':'a','page':'x','text':'prefix red'}, {'id':'b','page':'x','text':'heading\n\nwire suffix'}]
        result=validate_questions([question(),question() ],chunks)
        self.assertTrue(any('duplicate' in x.lower() for x in result['errors']))
        self.assertTrue(any('boundary' in x.lower() for x in result['errors']))

    def test_unanswerable_probe_and_many_matches_are_warnings(self):
        chunks=[{'id':str(i),'page':'x','text':'red wire present'} for i in range(4)]
        rows=[question(),question(question_id='Q2',answerable=False,evidence_snippets=[],expected_facts=[],absent_probes=['present'])]
        result=validate_questions(rows,chunks)
        self.assertEqual(result['errors'],[])
        self.assertTrue(any('4' in x for x in result['warnings']))
        self.assertEqual(result['probes'][0]['matches'],4)

    def test_followup_without_history_and_bad_schema(self):
        result=validate_questions([question(turn=2,gold_history=[]),question(question_id='Q2',split='invalid')],[])
        self.assertTrue(any('history' in x.lower() for x in result['errors']))
        self.assertTrue(any('split' in x.lower() for x in result['errors']))
