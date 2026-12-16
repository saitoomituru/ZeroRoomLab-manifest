import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOC = (ROOT / "docs/research/source-label-comparison.ja.md").read_text()
LABEL = "設計者が着想元に挙げたのはセフィロトの生命の樹です。"


def card(show_source):
    body = DOC.split("<!-- card -->")[1].split("<!-- /card -->")[0].strip()
    return {"label": LABEL if show_source else "", "body": body}


class LabelTest(unittest.TestCase):
    def test_only_label_changes(self):
        a, b = card(False), card(True)
        self.assertEqual({k for k in a if a[k] != b[k]}, {"label"})
        self.assertIn(b["label"], DOC)
        self.assertIn("独立", a["body"])
        for cue in ("セフィロト", "生命の樹", "ふさもふ", "齋藤"):
            self.assertNotIn(cue, a["body"])

    def test_expectation_above_one_allows_extinction(self):
        offspring = {0: 0.5, 4: 0.5}
        self.assertEqual(sum(offspring.values()), 1)
        self.assertEqual(sum(n * p for n, p in offspring.items()), 2)
        self.assertGreater(offspring[0], 0)
