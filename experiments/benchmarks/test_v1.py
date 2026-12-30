"""Independent expectations for public development fixtures. No model calls."""
import json
from pathlib import Path
from statistics import median
from tempfile import TemporaryDirectory
import unittest

from regression_lab import engine, grading, replay
import v1


class StructureTests(unittest.TestCase):
    def test_parcel_fixes_are_independent_and_can_stop(self):
        self.assertEqual(v1.parcel_errors(numeric=False, strict=False), {'50000', '050001'})
        self.assertEqual(v1.parcel_errors(numeric=True, strict=False), {'50000'})
        self.assertEqual(v1.parcel_errors(numeric=False, strict=True), {'050001'})
        self.assertEqual(v1.parcel_errors(numeric=True, strict=True), set())

    def test_capacity_is_a_veto_and_one_change_cannot_escape(self):
        records = [v1.cache(mask) for mask in range(8)]
        # Independent enumeration in binary order. The all-hit configuration is illegal.
        self.assertEqual(records, [(0, 0), (7, 6), (5, 3), None,
                                   (4, 3), None, (9, 6), None])
        for bit in (1, 2, 4):
            neighbor = records[1 ^ bit]
            self.assertTrue(neighbor is None or neighbor[0] < 7)
        self.assertEqual(v1.frontier(records), {0, 2, 6})
        self.assertEqual(v1.frontier([None, (2, 1), (2, 1), (2, 2)]), {1, 2})

    def test_shift_splits_the_eligible_parents(self):
        changed = [v1.cache(m, v1.SHIFT) for m in range(8)]
        self.assertEqual(changed, [(0, 0), (10, 6), (3, 3), None,
                                   (3, 3), None, (6, 6), None])
        # First trace alone prefers 6. Each of 6 and 1 wins one trace.
        self.assertEqual(v1.trace_winners(v1.BASE), {6})
        self.assertEqual(v1.trace_winners(v1.BASE, v1.SHIFT), {1, 6})
        self.assertEqual(v1.trace_winners('BC'), {6})
        # Same two eligible revisions, one prior attempt from A alone.
        attempts = {1: 1, 6: 0}
        totals = {m: v1.cache(m)[0] + changed[m][0] for m in attempts}
        self.assertEqual(max(totals, key=totals.get), 1)
        eligible = v1.trace_winners(v1.BASE, v1.SHIFT)
        self.assertEqual(min(eligible, key=attempts.get), 6)

    def test_timing_is_paired_repeatable_and_can_reverse(self):
        first = v1.timings()
        self.assertEqual(first, v1.timings())
        self.assertEqual(len(first), 5)
        self.assertGreater(first[0][0], first[0][1])
        self.assertEqual([median(values) for values in zip(*first)], [8, 10])
        self.assertEqual(sum(a < b for a, b in first), 4)

    def test_waiver_and_absence_have_priority(self):
        for request, expected in v1.TRIAGE:
            self.assertEqual(v1.triage(request), expected)
            reordered = dict(reversed(list(request.items())))
            self.assertEqual(v1.triage(reordered), expected)
        self.assertEqual({answer for row, answer in v1.TRIAGE if row['hours'] == 4},
                         {'FLAG', 'HOLD', 'CLEAR'})

    def test_unspecified_id_and_unresolved_work_are_not_losses(self):
        for value in ('', None):
            self.assertIsNone(v1.triage({'id': value, 'hours': 4, 'waived': False}))
        result = {'state': 'complete', 'totals': {'local': {'pass': 3, 'unresolved': 1}}}
        self.assertIsNone(v1.outcome(result))

    def test_calibration_catches_wrong_keys_and_grader_shortcuts(self):
        controls = v1.controls()
        self.assertEqual(grading.calibrate(controls)['errors'], [])
        for verdict in ('pass', 'fail', 'unresolved'):
            bad = grading.calibrate(controls, lambda case, response: (verdict, 'constant'))
            self.assertTrue(bad['errors'])
        corrupted = [(name, dict(case, expected={}), reply, label)
                     for name, case, reply, label in controls]
        self.assertTrue(grading.calibrate(corrupted)['errors'])


class HandoffTests(unittest.TestCase):
    def test_one_outcome_per_conversation_and_delayed_failure(self):
        with TemporaryDirectory() as tmp:
            for variant, expected in [('correct', True), ('forget', False), ('strict', False)]:
                path = Path(tmp) / variant
                result = v1.run(path, variant)
                self.assertEqual(v1.outcome(result), expected)
                self.assertEqual(result['calls'], 4)
                self.assertEqual(result['failures'], int(not expected))
                self.assertEqual(v1.verify(path), 4)
                self.assertEqual(list(result['first'].values())[:3], [{'local': 'pass'}] * 3)

    def test_resume_and_replay(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / 'resumed'
            self.assertIsNone(v1.outcome(v1.run(path, 'correct', limit=2)))
            with self.assertRaises(ValueError):
                v1.verify(path)
            with self.assertRaises(ValueError):
                v1.run(path, 'forget')
            self.assertTrue(v1.outcome(v1.run(path, 'correct', limit=2)))
            self.assertEqual(v1.verify(path), 4)
            fresh = Path(tmp) / 'fresh'
            v1.run(fresh, 'correct')
            def answers(d):
                log = json.loads((d / 'private.json').read_text())
                return [(row['prompt'], row['response']) for row in log['answers'].values()]
            self.assertEqual(answers(path), answers(fresh))
