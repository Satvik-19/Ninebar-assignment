"""Citation validation accepts only retrieved source markers."""
import unittest
from app.generation.citations import validate_citations


class CitationTest(unittest.TestCase):
    def setUp(self):
        self.chunks=[{'chunk_id':'doc:sec:001','doc':'Doc','url':'https://example.test','heading_path':['Doc','Section'],'text':'fact'}]

    def test_valid_marker_maps_source(self):
        r=validate_citations('Fact [1].',self.chunks,'answer')
        self.assertEqual(r['citations'][0]['chunk_id'],'doc:sec:001')
        self.assertEqual(r['citations'][0]['marker'],'[1]')
        self.assertEqual(r['issues'],[])

    def test_missing_malformed_and_fabricated_are_flagged(self):
        r=validate_citations('Fact [42] [x] [1,2] [0].',self.chunks,'answer')
        self.assertIn('unretrieved_citation',r['issues'])
        self.assertIn('malformed_citation',r['issues'])
        self.assertIn('missing_citation',r['issues'])
        self.assertNotIn('[42]',r['answer'])
        self.assertEqual(r['citations'],[])

    def test_abstention_does_not_require_citation(self):
        self.assertEqual(validate_citations('Not enough evidence.',self.chunks,'abstain')['issues'],[])
