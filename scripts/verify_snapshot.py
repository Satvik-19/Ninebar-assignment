"""Verify saved documentation snapshots offline against a planning manifest."""

import argparse
import hashlib
import json
from html.parser import HTMLParser
from pathlib import Path


class PageParser(HTMLParser):
    """Collect visible heading text and HTML table counts, ignoring scripts."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.headings = []
        self.tables = 0
        self._heading = None
        self._ignored = 0
        self.visible = []

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "noscript"):
            self._ignored += 1
        if self._ignored:
            return
        if tag == "table":
            self.tables += 1
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self._heading = {"level": int(tag[1]), "id": dict(attrs).get("id"), "parts": []}

    def handle_data(self, data):
        if not self._ignored:
            self.visible.append(data)
            if self._heading is not None:
                self._heading["parts"].append(data)

    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript") and self._ignored:
            self._ignored -= 1
            return
        if self._ignored:
            return
        if self._heading is not None and tag == "h" + str(self._heading["level"]):
            heading = self._heading
            self.headings.append({"level": heading["level"], "id": heading["id"],
                                  "text": " ".join("".join(heading["parts"]).split())})
            self._heading = None


def verify_page(page, root):
    """Return findings; compare hashes and exact ordered headings inside every range."""
    path = root / page["path"]
    result = {"page": page["title"], "size": 0, "hash": "-", "tables": 0,
              "headings_found": 0, "headings_expected": 0, "block": True, "errors": []}
    if not path.is_file():
        result["errors"].append("file missing")
        return result
    content = path.read_bytes()
    result["size"] = len(content)
    digest = hashlib.sha256(content).hexdigest()
    result["hash"] = digest[:12]
    if digest != page["sha256"]:
        result["errors"].append("hash mismatch")
    parser = PageParser()
    parser.feed(content.decode("utf-8", errors="replace"))
    result["tables"] = parser.tables
    visible = " ".join(parser.visible).lower()
    markers = ("just a moment...", "checking your browser before accessing", "verify you are human")
    title_found = any(h["level"] == 1 and h["text"] == page["title"] for h in parser.headings)
    result["block"] = (len(content) < page.get("minimum_bytes", 5000) or not title_found
                       or not any(h["level"] == 2 and h["id"] for h in parser.headings)
                       or any(marker in visible for marker in markers))
    if result["block"]:
        result["errors"].append("possible block page or missing main content")
    for section in page["included_heading_ranges"]:
        expected = section["expected_headings"]
        result["headings_expected"] += len(expected)
        if not expected:
            result["errors"].append("empty heading range")
            continue
        actual = parser.headings
        starts = [i for i, h in enumerate(actual) if h == expected[0]]
        boundary = section["end_boundary"]
        matched = False
        for i in starts:
            stop = len(actual)
            for j in range(i + 1, len(actual)):
                heading = actual[j]
                if heading["text"] == "On this page":
                    stop = j
                    break
                if boundary == "before next level-2 heading, or end of article" and heading["level"] <= 2:
                    stop = j
                    break
                if boundary.startswith("before ") and boundary != "before next level-2 heading, or end of article" and heading["text"] == boundary[7:]:
                    stop = j
                    break
            if actual[i:stop] == expected and expected[-1]["text"] == section["end"]:
                matched = True
                break
        if matched:
            result["headings_found"] += len(expected)
        else:
            missing = [h["text"] for h in expected if h not in actual]
            result["headings_found"] += len(expected) - len(missing)
            result["errors"].append("heading range mismatch: " + section["start"] +
                                    ("; missing: " + ", ".join(missing) if missing else " (order or boundary changed)"))
    if parser.tables != page["table_count"]:
        result["errors"].append("table count mismatch")
    return result


def main():
    argparser = argparse.ArgumentParser(description=__doc__)
    argparser.add_argument("--manifest", default="data/manifest.json")
    args = argparser.parse_args()
    root = Path(__file__).resolve().parent.parent
    manifest = json.loads((root / args.manifest).read_text(encoding="utf-8"))
    pages = manifest["pages"]
    if not pages:
        print("No pages in manifest")
        return 1
    failed = False
    print("Page | bytes | sha256 (12) | headings found/expected | tables | block | errors")
    for page in pages:
        result = verify_page(page, root)
        failed |= bool(result["errors"])
        print("{page} | {size} | {hash} | {headings_found}/{headings_expected} | {tables} | {block} | {errors}".format(
            **{**result, "errors": "; ".join(result["errors"]) or "-"}))
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
