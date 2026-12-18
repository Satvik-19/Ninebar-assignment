"""Exercise snapshot verification against deliberately small local fixtures."""

import hashlib
import tempfile
import unittest
from pathlib import Path

from scripts.verify_snapshot import verify_page


class SnapshotTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.path = self.root / "page.html"
        self.good = b'<html><h1>Example</h1><h2 id="start">Start</h2><h3 id="detail">Detail</h3><table><tr><td>data</td></tr></table></html>'
        self.path.write_bytes(self.good)
        self.page = {"title": "Example", "path": "page.html", "sha256": hashlib.sha256(self.good).hexdigest(),
                     "minimum_bytes": 1, "table_count": 1, "included_heading_ranges": [{"start": "Start", "end": "Detail", "end_boundary": "end of article", "expected_headings": [
                         {"level": 2, "id": "start", "text": "Start"}, {"level": 3, "id": "detail", "text": "Detail"}]}]}

    def test_valid_page(self):
        self.assertEqual(verify_page(self.page, self.root)["errors"], [])

    def test_missing_heading(self):
        self.page["included_heading_ranges"][0]["expected_headings"][1]["text"] = "Missing"
        self.assertTrue(any("heading range" in e for e in verify_page(self.page, self.root)["errors"]))

    def test_hash_mismatch(self):
        self.page["sha256"] = "0" * 64
        self.assertIn("hash mismatch", verify_page(self.page, self.root)["errors"])

    def test_block_page(self):
        self.path.write_text("<html><title>Just a moment...</title><h1>Just a moment...</h1></html>")
        self.assertTrue(verify_page(self.page, self.root)["block"])

    def test_missing_file(self):
        self.path.unlink()
        self.assertIn("file missing", verify_page(self.page, self.root)["errors"])

    def test_table_count_mismatch(self):
        self.page["table_count"] = 2
        self.assertIn("table count mismatch", verify_page(self.page, self.root)["errors"])
