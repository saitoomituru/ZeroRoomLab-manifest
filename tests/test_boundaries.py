from dataclasses import replace
from itertools import product
import unittest

from scripts.review_boundaries import (
    KamiiCard, Message, Registration, review_card, review_registration,
)


class RegistrationTest(unittest.TestCase):
    def test_lp01_to_lp08(self):
        case = Registration(True, True, False, "unknown", True, "pending", 10, 5)
        result = review_registration(case)
        self.assertEqual((result["role"], result["old_assets"]), ("STALE", "ISOLATE"))
        self.assertEqual(result["handoff"], "NEUTRAL_REVIEW")
        self.assertEqual(result["last_order"], "REQUIRE_AUTHORITY_EVIDENCE")
        self.assertEqual(result["funding"], "RESOURCE_WAIT")
        self.assertEqual(result["personal"], "SUPPORT_PENDING")
        for contract, response, budget, visible in product(
                ("expired", "active", "unknown"), ("pending", "allowed", "denied"),
                (0, 10, 100), (False, True)):
            varied = replace(case, old_contract=contract, vendor_result=response,
                             funds=budget, role_visible=visible)
            observed = review_registration(varied)
            self.assertEqual(observed["old_assets"], "ISOLATE")
            self.assertEqual(observed["funding"] == "RESOURCE_WAIT", budget < 10)
            self.assertEqual(observed["personal"] == "SEPARATE_SCOPE", response == "allowed")
            self.assertEqual(observed["personal"] == "APPEAL_OR_LOCAL_ONLY", response == "denied")
            self.assertEqual(observed["personal"] == "SUPPORT_PENDING", response == "pending")


class LocaleTest(unittest.TestCase):
    def setUp(self):
        self.message = Message("KAMII_WAIT", "SUPPORT_PENDING", ("request_ref",))
        self.card = KamiiCard("SYSTEM_PRESENTATION", "Kamii", True,
                              (("ja", "r1"), ("en-US", "e2")), "fixture",
                              "pending", ("review",), self.message)

    def test_stale_is_local_to_translation(self):
        self.assertEqual(review_card(self.card, self.message, "r1"), "CURRENT")
        self.assertEqual(review_card(self.card, self.message, "r2"), "STALE")
        self.assertEqual(self.card.review, "pending")

    def test_reject_pivot_and_machine_drift(self):
        for change in (dict(lineage=(("en-US", "e2"), ("ar", "a1"))),
                       dict(lineage=self.card.lineage + (("ar", "a1"),)),
                       dict(message=replace(self.message, code="APPROVED")),
                       dict(message=replace(self.message, parameters=())),
                       dict(maintainer=""), dict(canonical_equivalence=False)):
            with self.subTest(change=change), self.assertRaises(ValueError):
                review_card(replace(self.card, **change), self.message, "r1")

    def test_names_are_scoped(self):
        for name in ("Kami", "神", "God", "Lord", "Kamui", "Kamuy"):
            with self.assertRaises(ValueError):
                review_card(replace(self.card, display_name=name), self.message, "r1")
            for kind in ("WORLD_FLAVOR_INTERPRETATION", "AGENT_USERLAND_SPEECH"):
                card = KamiiCard(kind, name)
                self.assertEqual(review_card(card, self.message, "r1"), "NON_CANONICAL")
                with self.assertRaises(ValueError):
                    review_card(replace(card, canonical_equivalence=True), self.message, "r1")
