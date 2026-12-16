"""公開文書間で再計算できる対応と数値だけを照合する。"""
from decimal import Decimal
from pathlib import Path
import re
import unittest

from scripts.check_coordinate import CONTEXTS

DOCS = Path(__file__).resolve().parents[1] / "docs"


class DocumentContracts(unittest.TestCase):
    def test_deployment_does_not_renumber_contexts(self):
        doc = (DOCS / "projects/sphere-deployment-usecases.ja.md").read_text()
        table = doc.split("### 6.1 ")[1].split("## 7.")[0]
        rows = re.findall(r"^\| (\d+)\.x+(?:\.n)? \| ([^|]+) \|", table, re.M)
        normalize = lambda s: s.removesuffix(" Context").replace("World-Law", "World Law")
        self.assertEqual(rows, [(str(i), "Developer" if not i else normalize(context))
                                for i, context in enumerate(CONTEXTS)])

    def test_selector_meanings(self):
        theory = DOCS / "theory"
        canon = (theory / "fam-module-selector-and-fold-scope.ja.md").read_text()
        for rule in ("self = FAM module", "this = current node",
                     "prev / next = L-axis structural traversal",
                     "before / after = mL-axis runtime semantic traversal"):
            self.assertIn(rule, canon)
        for name in ("fam-overview", "fam-execution"):
            doc = (theory / f"{name}.ja.md").read_text()
            for rule in ("`self`は現FAMmodule", "`this`は現node"):
                self.assertIn(rule, doc.replace(" ", ""))
            self.assertIn("(fam-module-selector-and-fold-scope.ja.md)", doc)

    def test_nominal_energy_and_comparison_points(self):
        doc = (DOCS / "projects/2026-11-05-winter-survival-cogeneration.ja.md").read_text()
        capacity = Decimal("12.8") * 18 * 4
        self.assertIn(f"{capacity} Wh", doc)
        rows = re.findall(r"^\| (\d+)W \| (\d+)Wh \| 約([\d.]+)% \|", doc, re.M)
        self.assertEqual([int(row[0]) for row in rows], [5, 10, 20])
        for watts, wh, percent in rows:
            self.assertEqual(int(watts) * 12, int(wh))
            self.assertEqual(round(Decimal(wh) * 100 / capacity, 1), Decimal(percent))
