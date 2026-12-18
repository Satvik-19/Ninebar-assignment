"""Abstention score calibration uses only explicitly supplied dev labels."""
import unittest
from eval.calibrate_abstention import calibrate


class CalibrationTest(unittest.TestCase):
    def test_coverage_precision_recall(self):
        rows=[{'split':'dev','answerable':False,'top_score':0.2},
              {'split':'dev','answerable':True,'top_score':0.4},
              {'split':'dev','answerable':True,'top_score':0.8}]
        r=calibrate(rows,[0.3,0.5])
        self.assertAlmostEqual(r[0]['coverage'],2/3)
        self.assertEqual(r[0]['abstention_precision'],1)
        self.assertEqual(r[0]['abstention_recall'],1)
        self.assertEqual(r[1]['abstention_precision'],0.5)

    def test_rejects_any_test_rows(self):
        with self.assertRaises(ValueError):calibrate([{'split':'test','answerable':False,'top_score':0.1}],[0.5])
