"""All examples in this module are fictional."""
import copy
from html.parser import HTMLParser
import json
from pathlib import Path
import unittest

from court_integrity.engine import check_submission
from court_integrity.navigation import citation_groups, citation_index
from court_integrity.report import render_html


class Links(HTMLParser):
    def __init__(self, document):
        super().__init__()
        self.ids = []
        self.links = []
        self.tags = []
        self.feed(document)
        self.close()

    def handle_starttag(self, tag, attrs):
        self.tags.append(tag)
        for name, value in attrs:
            if name == "id":
                self.ids.append(value)
            if name == "href":
                self.links.append(value)


class SourceNavigation(unittest.TestCase):
    def test_preserves_report_and_every_reference(self):
        example = Path(__file__).resolve().parents[1] / "examples" / "adverse.json"
        report = check_submission(json.loads(example.read_text(encoding="utf-8")))
        before = copy.deepcopy(report)
        document = render_html(report)
        self.assertEqual(report, before)
        self.assertEqual(document, render_html(report))
        links = Links(document)
        self.assertEqual(len(links.ids), len(set(links.ids)))
        self.assertTrue(links.links)
        self.assertTrue(all(x.startswith("#") and x[1:] in links.ids for x in links.links))
        count = len(report["citation_checks"])
        self.assertEqual(links.links.count("#citation-index"), count)
        self.assertCountEqual([x for x in links.links if x != "#citation-index"],
                              [f"#reference-{i}" for i in range(1, count + 1)])
        self.assertIn("HUMAN REVIEW REQUIRED", document)
        self.assertIn("SOURCE_NOT_SUPPLIED", document)

    def test_missing_and_repeated_references_are_kept(self):
        rows = [dict(source_id=s, locator=p) for s, p in
                [("a", ""), ("b", "p.1"), ("a", ""), ("a", "p.1"), ("a", "p.2")]]
        self.assertEqual(list(citation_groups(rows).items()),
                         [(("a", ""), [1, 3]), (("b", "p.1"), [2]),
                          (("a", "p.1"), [4]), (("a", "p.2"), [5])])

    def test_markup_is_inert_and_target_is_generated(self):
        untrusted = '<script>alert(1)</script><a href="https://example.invalid">'
        row = dict.fromkeys(("source_id", "locator", "claim_id", "block_id", "text_status"), untrusted)
        document = citation_index([row])
        links = Links(document)
        self.assertEqual(links.links, ["#reference-1"])
        self.assertNotIn("script", links.tags)
        self.assertEqual(document.count("&lt;script&gt;"), 5)

    def test_empty_report_has_no_empty_navigation(self):
        self.assertEqual(citation_index([]), "")

    def test_first_occurrence_order_matches_separate_scans(self):
        rows = [dict(source_id=str(n % 31), locator=str(n % 11)) for n in range(5000)]
        result = citation_groups(rows)
        self.assertEqual(sum(map(len, result.values())), len(rows))
        for (source, locator), values in result.items():
            self.assertEqual(values, [i for i, x in enumerate(rows, 1)
                                      if x["source_id"] == source and x["locator"] == locator])
