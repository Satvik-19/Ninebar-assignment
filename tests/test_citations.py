"""Citation parsing and validation against only the retrieved sources."""
import unittest
from app.generation.citations import parse_citations, validate_citations


class CitationTest(unittest.TestCase):
    def setUp(self):
        self.chunks=[{'chunk_id':f'doc:sec:{i:03d}','doc':f'Doc {i}','url':f'https://example.test/{i}',
                      'heading_path':['Doc',f'Section {i}'],'text':f'fact {i}'} for i in range(1,6)]

    def test_actual_grouped_forms_and_mapping(self):
        for marker,expected in [('[2, 4]',[2,4]),('[1, 3, 5]',[1,3,5]),('[1, 2]',[1,2]),('[1, 2, 3, 5]',[1,2,3,5])]:
            r=validate_citations('Fact '+marker+'.',self.chunks,'answer')
            self.assertEqual(r['issues'],[])
            self.assertEqual([c['chunk_id'] for c in r['citations']],[f'doc:sec:{i:03d}' for i in expected])
            self.assertEqual([c['url'] for c in r['citations']],[f'https://example.test/{i}' for i in expected])
            self.assertEqual(r['answer'],'Fact '+''.join(f'[{i}]' for i in expected)+'.')

    def test_duplicate_and_explicit_chunk_ids(self):
        r=validate_citations('Facts [1, 1, 2] and [doc:sec:002].',self.chunks,'answer')
        self.assertEqual(r['issues'],[])
        self.assertEqual([c['chunk_id'] for c in r['citations']],['doc:sec:001','doc:sec:002'])
        self.assertEqual(r['answer'],'Facts [1][2] and [2].')
        r=validate_citations('Fact [1][1].',self.chunks,'answer')
        self.assertEqual(r['answer'],'Fact [1].')
        self.assertEqual(len(r['citations']),1)

    def test_parser_reports_malformed_tokens_without_resolving(self):
        tokens,issues=parse_citations('Text [1, 2] [1,,2] [0] [broken')
        self.assertEqual(tokens[0]['references'],['1','2'])
        self.assertIn('malformed_citation',issues)

    def test_unknown_unretrieved_and_missing_are_flagged(self):
        r=validate_citations('Fact [42] [other:sec:001] [x] [1,,2] [0].',self.chunks,'answer')
        self.assertIn('unretrieved_citation',r['issues'])
        self.assertIn('malformed_citation',r['issues'])
        self.assertIn('missing_citation',r['issues'])
        self.assertEqual(r['citations'],[])

    def test_invalid_source_among_valid_is_not_silent(self):
        r=validate_citations('Fact [1, 99].',self.chunks,'answer')
        self.assertIn('unretrieved_citation',r['issues'])

    def test_huge_numeric_reference_is_rejected(self):
        result=validate_citations('Fact ['+('9'*5000)+'].',self.chunks,'answer')
        self.assertIn('unretrieved_citation',result['issues'])

    def test_missing_or_ambiguous_source_metadata_is_flagged(self):
        incomplete=[{'chunk_id':'doc:sec:001','text':'fact'}]
        result=validate_citations('Fact [1].',incomplete,'answer')
        self.assertIn('missing_source_metadata',result['issues'])
        duplicate=[self.chunks[0],dict(self.chunks[0],url='https://different.test')]
        result=validate_citations('Fact [1].',duplicate,'answer')
        self.assertIn('ambiguous_retrieval_context',result['issues'])

    def test_abstention_does_not_require_citation(self):
        self.assertEqual(validate_citations('Not enough evidence.',self.chunks,'abstain')['issues'],[])
