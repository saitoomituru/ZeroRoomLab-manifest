import unittest
from dataclasses import replace
from itertools import product

from scripts.joint_review import Reference, assess_chips, cluster, resolve, review_route

ORIGIN = Reference("self", "recipe", "1", "oven")
TARGET = Reference("device", "spec", "2", "oven")
CATALOG = {ORIGIN: {"semantic"}, TARGET: {"fact"}}
ALLOWED = {(ORIGIN, TARGET)}


class JointTest(unittest.TestCase):
    def test_transition_is_directed_and_local_to_edge(self):
        self.assertEqual(resolve(ORIGIN, ORIGIN, "subjective", CATALOG, set()), "CANDIDATE")
        self.assertEqual(resolve(ORIGIN, ORIGIN, "objective", CATALOG, set()), "UNKNOWN")
        self.assertEqual(resolve(TARGET, ORIGIN, "subjective", CATALOG, ALLOWED), "BLOCKED")
        for other in (replace(TARGET, revision="1"), replace(TARGET, node="fry"),
                      replace(TARGET, module="copy"), replace(TARGET, fold="science")):
            self.assertEqual(resolve(ORIGIN, other, "objective", CATALOG, ALLOWED), "UNKNOWN")
            broader = {**CATALOG, other: {"fact"}}
            self.assertEqual(resolve(ORIGIN, other, "objective", broader, ALLOWED), "BLOCKED")

    def test_all_route_combinations(self):
        # 2 × 2 × 2 × 3 × 4。上限一致と超過、未観測、権限不明を同時に扱う。
        ready = []
        for edge, current, fact, grant, limit in product(
                (False, True), (False, True), (False, True),
                (None, False, True), (None, 250, 380, 400)):
            target = TARGET if current else replace(TARGET, revision="old")
            catalog = {ORIGIN: set(), TARGET: {"fact" if fact else "semantic"}}
            ref = resolve(ORIGIN, target, "objective", catalog, ALLOWED if edge else set())
            result = review_route(request=380, limit=limit, authority=grant, reference=ref)
            self.assertEqual(result["requested"], 380)
            self.assertEqual(result["completed"], ())
            self.assertEqual("LAST_ORDER" in result["reasons"], limit == 250)
            self.assertEqual("UNKNOWN" in result["reasons"], limit is None)
            if result["status"] == "PLAN_ONLY":
                ready.append((edge, current, fact, grant, limit))
            else:
                self.assertEqual(result["status"], "STOP")
                self.assertTrue(result["reasons"])
        self.assertEqual(ready, [(True, True, True, True, 380), (True, True, True, True, 400)])

    def test_partial_route_and_independent_alternative(self):
        ref = resolve(ORIGIN, TARGET, "objective", CATALOG, ALLOWED)
        common = dict(request=380, completed=("prep",), reference=ref)
        stopped = review_route(**common, limit=250, authority=True)
        alternative = review_route(**common, limit=400, authority=None)
        self.assertEqual(stopped["reasons"], ["LAST_ORDER"])
        self.assertEqual(stopped["completed"], ("prep",))
        self.assertEqual(alternative["reasons"], ["NO_AUTHORITY"])
        self.assertEqual(review_route(**common, limit=400, authority=True)["status"], "PLAN_ONLY")

    def test_conflicting_observations_survive_partial_resolution(self):
        events = [("A", "output stopped", "observed"), ("A", "network", "unknown"),
                  ("A", "all routes down", "unknown"), ("A", "model", "supported")]
        before = cluster(events)
        self.assertEqual(before[2]["all routes down"], "unknown")
        events.extend([("B", "other route responded", "observed"),
                       ("B", "all routes down", "rejected"), ("C", "model", "rejected")])
        observations, evidence, states = cluster(events)
        self.assertEqual(observations, [("A", "output stopped"), ("B", "other route responded")])
        self.assertEqual(states, {"network": "unknown", "all routes down": "rejected",
                                  "model": "conflict"})
        self.assertEqual(evidence["model"], [("A", "supported"), ("C", "rejected")])
        self.assertEqual(cluster(reversed(events))[2], states)
        with self.assertRaises(ValueError):
            cluster([("", "model", "supported")])

    def test_goal_does_not_determine_safety(self):
        for safety in ("PASS", "FAIL", "UNKNOWN"):
            for dish, taste, expected in (("chips", True, "PASS"), ("chips", False, "FAIL"),
                                          ("fries", True, "FAIL"), ("chips", None, "UNKNOWN"),
                                          (None, None, "UNKNOWN")):
                self.assertEqual(assess_chips(dish, taste, safety), (expected, safety))
