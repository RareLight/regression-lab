"""Prospective timing of a decision matters as much as the action."""
import unittest

from decision import choose


class DecisionTests(unittest.TestCase):
    def test_uncertainty_has_priority_even_when_a_probe_passed(self):
        self.assertEqual(choose((0, 0), None, established=False), 'abstain')
        self.assertEqual(choose((0, 0), None, established=True), 'stop')

    def test_use_only_available_evidence(self):
        self.assertEqual(choose((2, 1), None), 'probe')
        self.assertEqual(choose((2, 1), (0, 0)), 'direct')
        self.assertEqual(choose((2, 1), (1, 0)), 'local')
        self.assertEqual(choose((2, 1), (1, 2), interacts=True), 'retain')
        self.assertEqual(choose((2, 1), (1, 2)), 'local')
        self.assertEqual(choose((2, 1), (1, 2), interacts=True, protected=False), 'local')

    def test_budget_cannot_be_borrowed_from_confirmation(self):
        self.assertEqual(choose((1, 0), None, remaining=0), 'defer')
        self.assertEqual(choose((2, 1), (1, 2), interacts=True, remaining=1), 'local')
        self.assertEqual(choose((2, 1), (1, 2), interacts=True, remaining=0), 'defer')

    def test_numeric_cutoffs_are_inclusive(self):
        self.assertEqual(choose((100, 100), (110, 80), work=True), 'direct')
        self.assertEqual(choose((100, 100), (111, 79), work=True, interacts=True), 'local')
        self.assertEqual(choose((100, 100), (100, 91), work=True), 'local')
        self.assertEqual(choose((100, 100), (101, 92), work=True, interacts=True), 'retain')
