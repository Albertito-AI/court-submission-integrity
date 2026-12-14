import unittest

from domain import analyse, EXAMPLE


class ContextTests(unittest.TestCase):
    def test_exception_outside_quotation(self):
        result = analyse(EXAMPLE)
        cue = result["nearby_cues"][0]
        start, end = cue["range"]
        self.assertEqual(EXAMPLE["source_passage"][start:end], "unless")
        self.assertEqual(result["filing_decision"], "NONE")

    def test_cue_inside_and_unicode_offsets(self):
        result = analyse(dict(EXAMPLE, source_passage="詞. Do not enter.", quotation="Do not enter."))
        self.assertEqual(result["quotation_range"], [3, 16])
        self.assertEqual(result["nearby_cues"], [])
        self.assertTrue(result["human_review_required"])

    def test_ambiguous_and_unresolved(self):
        result = analyse(dict(EXAMPLE, source_passage="aaa", quotation="aa"))
        self.assertEqual(result["status"], "AMBIGUOUS")
        self.assertEqual(analyse(dict(EXAMPLE, quotation="must"))["status"], "UNRESOLVED")

    def test_bare_locator(self):
        with self.assertRaises(ValueError):
            analyse(dict(EXAMPLE, locator="8"))
