"""Behavioral tests for retrieval relevance and synthetic gold validation."""
import unittest

from eval.metrics import score_question, summarize, bootstrap_ci


class RetrievalMetricTests(unittest.TestCase):
    def test_multiple_snippets_and_ranks(self):
        row={'answerable':True,'evidence_snippets':['red wire','blue wire']}
        result=score_question(row,['blue wire first','irrelevant','RED   WIRE'])
        self.assertEqual(result['recall@3'],1.0)
        self.assertEqual(result['recall@5'],1.0)
        self.assertEqual(result['hit@1'],1.0)
        self.assertEqual(result['mrr'],1.0)

    def test_partial_multi_snippet_coverage(self):
        row={'answerable':True,'evidence_snippets':['alpha','beta','gamma']}
        score=score_question(row,['none','alpha','none','beta'])
        self.assertAlmostEqual(score['recall@3'],1/3)
        self.assertAlmostEqual(score['recall@5'],2/3)
        self.assertEqual(score['hit@1'],0)
        self.assertEqual(score['mrr'],0.5)

    def test_zero_hit_and_unanswerable_exclusion(self):
        answerable={'answerable':True,'evidence_snippets':['alpha','beta']}
        result=score_question(answerable,['none'])
        self.assertEqual(result['recall@3'],0)
        self.assertEqual(result['mrr'],0)
        self.assertIsNone(score_question({'answerable':False,'evidence_snippets':[]},['alpha']))

    def test_ties_follow_given_retrieval_order(self):
        row={'answerable':True,'evidence_snippets':['correct']}
        self.assertEqual(score_question(row,['wrong','correct'])['mrr'],0.5)

    def test_bootstrap_is_deterministic_and_slices_exclude_unanswerable(self):
        self.assertEqual(bootstrap_ci([1,1,1],seed=4),(1,1))
        rows=[({'answerable':True,'evidence_snippets':['one'],'tags':['factual'],'turn':1,'split':'dev'},['one']),
              ({'answerable':False,'evidence_snippets':[],'tags':['unanswerable'],'turn':2,'split':'test'},[])]
        summary=summarize(rows,bootstrap_samples=50)
        self.assertEqual(summary['overall']['n'],1)
        self.assertEqual(summary['slices']['tag:factual']['n'],1)
        self.assertNotIn('tag:unanswerable',summary['slices'])

    def test_topic_switch_is_standalone_not_followup(self):
        rows=[({'answerable':True,'evidence_snippets':['fact'],'tags':['topic-switch'],'turn':2,'split':'test'},['fact'])]
        slices=summarize(rows,bootstrap_samples=20)['slices']
        self.assertIn('turn:standalone',slices)
        self.assertNotIn('turn:follow-up',slices)
