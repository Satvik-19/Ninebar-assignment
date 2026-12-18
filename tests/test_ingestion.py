"""Behaviour of frozen-section parsing and evidence-preserving chunking."""
import unittest

from app.ingestion.chunker import parse_and_chunk


class CharacterTokenizer:
    def encode(self, text):
        return list(text)


class ChunkingTest(unittest.TestCase):
    def test_table_headers_paths_and_frozen_sections(self):
        html = '''<section id="content"><h1>Example</h1>
        <h2 id="keep">Power</h2><p>Use <code>BOOT_ORDER=0xf21</code>.</p>
        <table><tr><th>Model</th><th>Supply</th></tr>
        <tr><td>Pi 5</td><td>5V/5A</td></tr></table>
        <h2 id="outside">Outside</h2><p>Excluded phrase</p></section>'''
        page = {"title": "Example", "url": "https://example.test", "path": "fake.html",
                "included_heading_ranges": [{"expected_headings": [{"id":"keep","level":2,"text":"Power"}],
                                             "end_boundary":"before next level-2 heading, or end of article"}]}
        result = parse_and_chunk(html, page, CharacterTokenizer(), target=350, limit=512)
        text = '\n'.join(chunk['text'] for chunk in result['chunks'])
        self.assertIn('Example > Power', text)
        self.assertIn('Model | Supply', text)
        self.assertIn('Pi 5 | 5V/5A', text)
        self.assertIn('`BOOT_ORDER=0xf21`', text)
        self.assertNotIn('Excluded phrase', text)
        self.assertEqual(result['tables'], 1)
        self.assertEqual(result['chunks'], parse_and_chunk(html, page, CharacterTokenizer(), target=350, limit=512)['chunks'])
        self.assertTrue(all(c['text'].strip() for c in result['chunks']))
        self.assertTrue(all(len(c['text']) <= 512 for c in result['chunks']))

    def test_spans_and_nested_table_are_retained(self):
        html = """<section id="content"><h1>Example</h1><h2 id="keep">Power</h2>
        <table><tr><th>Model</th><th>Supply</th></tr>
        <tr><td rowspan="2">Pi 5</td><td>5A</td></tr><tr><td>3A</td></tr>
        <tr><td>Pi 4</td><td><table><tr><td>3A nested</td></tr></table></td></tr></table></section>"""
        page = {"title":"Example", "url":"https://example.test", "path":"fake.html",
                "included_heading_ranges":[{"expected_headings":[{"id":"keep","level":2,"text":"Power"}],"end_boundary":"end of article"}]}
        result=parse_and_chunk(html,page,CharacterTokenizer(),target=350,limit=512)
        text='\n'.join(c['text'] for c in result['chunks'])
        self.assertIn('Pi 5 | 5A',text)
        self.assertIn('Pi 5 | 3A',text)
        self.assertIn('3A nested',text)
        self.assertEqual(result['span_tables'],1)
        self.assertEqual(result['nested_tables'],1)

    def test_table_inside_list_wrapper_is_not_flattened(self):
        html='<section id="content"><h1>Example</h1><h2 id="keep">Power</h2><ul><li><div><table><tr><th>Model</th><th>Supply</th></tr><tr><td>Pi 5</td><td>5A</td></tr></table></div></li></ul></section>'
        page={"title":"Example","url":"https://example.test","path":"fake.html","included_heading_ranges":[{"expected_headings":[{"id":"keep","level":2,"text":"Power"}],"end_boundary":"end of article"}]}
        result=parse_and_chunk(html,page,CharacterTokenizer(),target=350,limit=512)
        self.assertEqual(result['tables'],1)
        self.assertIn('Model | Supply',result['chunks'][0]['text'])
        self.assertIn('Pi 5 | 5A',result['chunks'][0]['text'])

    def test_colspan_retains_column_meaning(self):
        html = '<section id="content"><h1>Example</h1><h2 id="keep">Power</h2><table><tr><th>Model</th><th>Voltage</th><th>Current</th></tr><tr><td>Pi 5</td><td colspan="2">5V/5A</td></tr></table></section>'
        page={"title":"Example","url":"https://example.test","path":"fake.html","included_heading_ranges":[{"expected_headings":[{"id":"keep","level":2,"text":"Power"}],"end_boundary":"end of article"}]}
        result=parse_and_chunk(html,page,CharacterTokenizer(),target=350,limit=512)
        self.assertIn('Pi 5 | 5V/5A | 5V/5A',result['chunks'][0]['text'])

    def test_oversize_code_splits_at_line_boundaries(self):
        lines=['  command_%d --value=abcdef' % i for i in range(8)]
        html='<section id="content"><h1>Example</h1><h2 id="keep">Power</h2><pre>'+('\n'.join(lines))+'</pre></section>'
        page={"title":"Example","url":"https://example.test","path":"fake.html","included_heading_ranges":[{"expected_headings":[{"id":"keep","level":2,"text":"Power"}],"end_boundary":"end of article"}]}
        result=parse_and_chunk(html,page,CharacterTokenizer(),target=90,limit=110)
        self.assertGreater(len(result['chunks']),1)
        for line in lines:
            self.assertTrue(any(line in c['text'] for c in result['chunks']),line)
        self.assertTrue(all(len(c['text'])<=110 for c in result['chunks']))

    def test_oversize_row_repeats_headers_and_respects_limit(self):
        html='<section id="content"><h1>Example</h1><h2 id="keep">Power</h2><table><tr><th>Model</th><th>Supply</th></tr><tr><td>Pi 5</td><td>'+('many ' * 200)+'</td></tr></table></section>'
        page={"title":"Example","url":"https://example.test","path":"fake.html","included_heading_ranges":[{"expected_headings":[{"id":"keep","level":2,"text":"Power"}],"end_boundary":"end of article"}]}
        result=parse_and_chunk(html,page,CharacterTokenizer(),target=200,limit=300)
        self.assertGreater(len(result['chunks']),1)
        self.assertTrue(all('Model | Supply' in c['text'] for c in result['chunks']))
        self.assertTrue(all(len(c['text'])<=300 for c in result['chunks']))
        self.assertTrue(any(e['type']=='split_table_row_over_limit' for e in result['exceptions']))


class EvidenceNormalizationTest(unittest.TestCase):
    def test_only_whitespace_and_case_change(self):
        from app.evaluation.normalization import normalize_evidence
        self.assertEqual(normalize_evidence('  Pi  5\n5V/5A  '), 'pi 5 5v/5a')
        self.assertNotEqual(normalize_evidence('5V/5A'),normalize_evidence('5V 5A'))
