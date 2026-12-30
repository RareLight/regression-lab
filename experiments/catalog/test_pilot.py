import unittest

import pilot


class CatalogTests(unittest.TestCase):
    rows = [('Lake', 'LAKE', 'Oak', '2024'), ('Oak', 'Pine', 'Elm', '2024')]

    def test_reference_and_all_indexes(self):
        for query, expected in [(' oak ', [0, 1]), ('Lake', [0]), ('2024', [0, 1]),
                                ('PINE', [1]), ('', []), (None, []), ('O', []), ('K', [])]:
            self.assertEqual(pilot.reference(self.rows, query), expected)
            for mask in range(64):
                catalog = pilot.Catalog(self.rows, mask)
                self.assertEqual(catalog.find(query), expected, (mask, query))

    def test_faults_and_transformations(self):
        for mask in (0, 63):
            find = pilot.Catalog(self.rows, mask).find
            self.assertEqual(find('Lake'), find('  lAKE  '))
            self.assertNotEqual(find('Lake'), find('Oak'))
            for faulty in ([1], [1, 0], [0, 0, 1]):
                with self.assertRaises(AssertionError):
                    pilot.check(self.rows, ['Oak'], lambda _: faulty)

    def test_equal_search_budgets_and_feasible_winners(self):
        def score(mask):
            return (mask.bit_count() > 2, 6 - mask.bit_count(), mask)
        for policy in pilot.POLICIES:
            for seed in range(30):
                path = pilot.search(policy, score, seed)
                self.assertEqual(len(path), 12)
                self.assertEqual(len(set(path)), 12)
                self.assertEqual(path[0], 0)
                self.assertTrue(all(0 <= mask < 64 for mask in path))
                self.assertFalse(score(min(path, key=score))[0])

    def test_storage_veto_and_scan_cost_match_the_index(self):
        queries = ['Lake', '2024', 'oak', '', None]
        score, greedy = pilot.costs(self.rows, queries)
        self.assertFalse(score(greedy)[0])
        self.assertTrue(score(63)[0])
        for mask in range(64):
            catalog = pilot.Catalog(self.rows, mask)
            rejected, work, used, _ = score(mask)
            self.assertEqual(used, sum(map(len, catalog.index.values())))
            self.assertEqual(rejected, used > 3)  # Seven distinct term/row pairs.
            scans = sum(2 for term in ('lake', '2024', 'oak') if term not in catalog.index)
            self.assertEqual(work, scans / len(queries))
