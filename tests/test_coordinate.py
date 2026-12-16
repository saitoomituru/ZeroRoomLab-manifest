import copy
import json
import re
import unittest
from pathlib import Path

from scripts.check_coordinate import CONTEXTS, NAMESPACES, V2, check, unique_fields


class CoordinateTest(unittest.TestCase):
    def setUp(self):
        self.record = json.loads(Path(__file__).with_name("fixtures").joinpath(
            "coordinate.json").read_text(), object_pairs_hook=unique_fields)

    def test_same_number_explicit_mapping_does_not_change_source(self):
        before = copy.deepcopy(self.record)
        check(self.record)
        self.assertEqual(self.record, before)

    def test_same_core_multiple_packages_and_namespaces(self):
        for namespace in NAMESPACES:
            for m, context in enumerate(CONTEXTS):
                case = copy.deepcopy(self.record)
                case["source"] = None
                case["target"].update(generation_namespace=namespace,
                                      user_context_solution_class=m)
                case["basis"] = {"context": context, "reference": f"fixture/{m}"}
                check(case)
                self.assertEqual(case["runner_core"], self.record["runner_core"])

    def test_presentation_copy_is_not_a_context(self):
        self.record["basis"]["context"] = "presentation"
        with self.assertRaisesRegex(ValueError, "責務"):
            check(self.record)
        del self.record["basis"]
        with self.assertRaises(ValueError):
            check(self.record)

    def test_axes_are_independent(self):
        for section, axes in (("source", ("presentation", "function", "semantic_kernel")),
                              ("target", ("user_context_solution_class", "sdk_series",
                                          "protocol_kernel_generation"))):
            for axis in axes:
                for bad in (False, -1, "1", 1.5, None):
                    with self.subTest(axis=axis, value=bad), self.assertRaises(ValueError):
                        case = copy.deepcopy(self.record)
                        case[section][axis] = bad
                        check(case)
        self.record["target"].update(sdk_series=0, protocol_kernel_generation=22)
        check(self.record)

    def test_route_authority_and_namespace(self):
        for key, bad in (("request", ["User", "m", "n"]), ("receipt", self.record["request"]),
                         ("authority", "approved"), ("runner_core", " ")):
            with self.subTest(key=key), self.assertRaises(ValueError):
                check({**self.record, key: bad})
        for key, bad in (("generation_namespace", "3"), ("user_context_solution_class", 5),
                         ("coordinate_system", "sphere-version-coordinate/1"),
                         ("mapping_status", "released"), ("presentation", 0)):
            with self.subTest(key=key), self.assertRaises(ValueError):
                check({**self.record, "target": {**self.record["target"], key: bad}})

    def test_documented_contract(self):
        theory = Path(__file__).resolve().parents[1] / "docs/theory"
        doc = (theory / "sphere-context-os-responsibility-coordinate.ja.md").read_text()
        rows = re.findall(r"^\| `(\d+)` \| [^|]+ \| ([^|]+) \|", doc, re.M)
        self.assertEqual(rows, [(str(i), name) for i, name in enumerate(CONTEXTS)])
        version = (theory / "sphereos-atlantis-versioning-and-bootstrap.ja.md").read_text()
        self.assertIn(V2, doc)
        for key, value in self.record["target"].items():
            self.assertIn(f"{key}: {value}\n", version)
        self.assertIn(" -> ".join(self.record["receipt"]), doc)
