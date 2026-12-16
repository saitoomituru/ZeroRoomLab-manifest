import json
import unittest
from pathlib import Path

from scripts.check_inheritance import check


class InheritanceTest(unittest.TestCase):
    def setUp(self):
        self.example = json.loads(Path(__file__).with_name("fixtures").joinpath(
            "inheritance.json").read_text())

    def test_ended_runtime_does_not_erase_historical_artifact(self):
        # #25 §8 の反例。現在の停止と過去の配布証拠が同時に成立する。
        doc = (Path(__file__).resolve().parents[1] / "docs/theory" /
               "sphere-context-os-responsibility-coordinate.ja.md").read_text()
        claims = dict(line.split(" = ", 1) for line in doc.splitlines()
                      if " = " in line and not line.startswith(" "))
        claims = {k.strip(): v for k, v in claims.items()}
        self.assertEqual(claims["current service operation"], "ENDED / UNAVAILABLE")
        self.assertEqual(claims["implementation／distribution evidence"], "PRESENT / PARTIAL")
        self.assertEqual(claims["non-implementation conclusion"], "NOT ESTABLISHED")
        self.assertEqual(claims["historical runtime completeness"], "UNKNOWN")

    def test_distinct_successor_and_emulation(self):
        for status in ("unavailable", "archive-only", "unknown"):
            for mode in ("successor", "legacy emulation"):
                case = dict(self.example, state_authority=status, mode=mode)
                check(case)
                with self.assertRaises(ValueError):
                    check(dict(case, identity_continuity=True))

    def test_reject_ambiguous_provenance(self):
        for key, value in (("source_foldlog", " "), ("retrieval_path", None),
                           ("retrieved_at", "2026-08-26"), ("mode", "original"),
                           ("successor_runtime_id", self.example["legacy_runtime_id"]),
                           ("identity_continuity", 0), ("state_authority", "live")):
            with self.subTest(key=key), self.assertRaises(ValueError):
                check({**self.example, key: value})
        for key in self.example:
            with self.subTest(missing=key), self.assertRaises(ValueError):
                check({k: v for k, v in self.example.items() if k != key})
