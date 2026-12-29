"""Small controls only. The study's incident graphs are held separately."""
import unittest

import ordering as o


class OrderingTests(unittest.TestCase):
    def test_protection_and_inclusive_elapsed_cost(self):
        self.assertEqual(len(o.LEGAL), 2160)
        self.assertEqual(o.elapsed('BCADFEG', ['B', 'AE', 'G', '']), 2 + 9 + 23 + 23)
        for order in ('BCDAEFG', 'AABCDEF', 'ABC', 'ABCDEFX'):
            with self.assertRaises(ValueError):
                o.elapsed(order, ['A'])
        with self.assertRaises(ValueError):
            o.elapsed(o.START, ['X'])

    def test_marginal_coverage_forces_gate(self):
        self.assertEqual(o.direct(['B', 'B', 'F', 'G']), 'BFAGCDE')
        self.assertEqual(o.direct(['BF', 'F', 'B', '']), 'BFACDEG')

    def test_parent_policy_keeps_specialists_and_breaks_ties(self):
        values = [(3, 4), (1, 5), (2, 6), (3, 4), (5, 1)]
        self.assertEqual(o.front(values), [0, 1, 4])
        self.assertEqual(o.front([list(pair) for pair in values]), [0, 1, 4])
        self.assertEqual(o.parent('local', values, [0]*5), 1)
        self.assertEqual(o.parent('retain', values, [2, 1, 0, 0, 0]), 4)

    def test_paths_are_bounded_unique_and_reproducible(self):
        def evaluate(order):
            return (o.elapsed(order, ['C']), o.elapsed(order, ['D']))
        for policy in ('random', 'local', 'retain'):
            run = o.search(policy, 3, evaluate)
            self.assertEqual(run, o.search(policy, 3, evaluate))
            self.assertEqual(run[0][0], o.START)
            self.assertEqual(len({row[0] for row in run}), 24)
            for index, (order, scores, source) in enumerate(run):
                self.assertEqual(evaluate(order), scores)
                if source is not None:
                    self.assertLess(source, index)
                    self.assertIn(order, o.swaps(run[source][0]))
        with self.assertRaises(ValueError):
            o.search('invalid', 3, evaluate)

    def test_finalist_can_be_original(self):
        runs = [[(o.START, (2, 3), None), ('BACDEFG', (4, 1), 0)]]
        self.assertEqual(o.finalist(runs), o.START)

    def test_matched_cohort_charges_all_evaluations(self):
        charged = []

        def score(order):
            charged.append(order)
            return (o.elapsed(order, ['B']), o.elapsed(order, ['F']))

        trials = o.cohort('BFADECG', score, range(6))
        self.assertEqual(len(charged), 2 + 6 * 3 * 24)
        self.assertEqual(o.finalist(trials['original']), o.START)
        for index in range(6):
            for policy in ('random', 'local', 'retain'):
                self.assertEqual(trials[policy][index], o.search(policy, index, score))
