"""Run from this directory: python -m unittest -v test_reasoner."""
import unittest
from reasoner import ancestors, all_classes, is_instance_of, conflicts, eligibility


class ReasonerTests(unittest.TestCase):
    def setUp(self):
        self.parents = {
            "RateOvercharge": ["Overcharge", "ContractViolation"],
            "Overcharge": ["Discrepancy"],
            "Undercharge": ["Discrepancy"],
        }
        self.disjoint = [("Overcharge", "Undercharge")]

    def test_direct_and_transitive_membership(self):
        self.assertTrue(is_instance_of(["RateOvercharge"], "RateOvercharge", self.parents))
        self.assertTrue(is_instance_of(["RateOvercharge"], "Discrepancy", self.parents))

    def test_multiple_parents(self):
        self.assertTrue(is_instance_of(["RateOvercharge"], "ContractViolation", self.parents))

    def test_reverse_not_entailed(self):
        self.assertFalse(is_instance_of(["Discrepancy"], "Overcharge", self.parents))

    def test_cycle_terminates(self):
        parents = {"A": ["B"], "B": ["A", "C"]}
        self.assertEqual(ancestors("A", parents), {"A", "B", "C"})
        self.assertFalse(is_instance_of(["A"], "D", parents))

    def test_multiple_assertions(self):
        self.assertEqual(all_classes(["RateOvercharge", "Undercharge"], self.parents),
                         {"RateOvercharge", "Overcharge", "ContractViolation",
                          "Undercharge", "Discrepancy"})

    def test_disjoint_direct(self):
        self.assertEqual(conflicts(["Overcharge", "Undercharge"], self.parents, self.disjoint),
                         {("Overcharge", "Undercharge")})

    def test_disjoint_inferred(self):
        self.assertEqual(conflicts(["RateOvercharge", "Undercharge"], self.parents, self.disjoint),
                         {("Overcharge", "Undercharge")})

    def test_no_detected_conflict(self):
        self.assertEqual(conflicts(["RateOvercharge"], self.parents, self.disjoint), set())

    def test_three_valued_rule(self):
        self.assertEqual(eligibility(True, True, False), "ELIGIBLE")
        self.assertEqual(eligibility(True, True, None), "UNKNOWN")
        self.assertEqual(eligibility(False, None, None), "NOT_ELIGIBLE")
        self.assertEqual(eligibility(True, True, True), "NOT_ELIGIBLE")

    def test_empty_collection(self):
        self.assertFalse(any([]))
        self.assertTrue(all([]))


if __name__ == "__main__":
    unittest.main()
