import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from regression_lab.engine import run, save
from regression_lab.review import prepare, reveal


class BlindReview(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.out = Path(tmp.name)
        self.sheet = self.out / "review.json"
        self.final = self.out / "reviewed.json"

    def trial(self, limit, out=None):
        return run(out or self.out, {"native": "", "released": "rules"},
                   {"ask": [[{"request": "review", "grader": "review"}]]},
                   lambda _: {"response": "same answer"}, limit)

    def complete(self, out=None):
        path = out or self.out
        self.assertEqual(self.trial(2, path)["state"], "complete")
        prepare(path)
        rows = json.loads((path / "review.json").read_text())
        for row in rows:
            row.update(verdict="partial", reason="Correct repair, unsupported test gap")
        return rows

    def test_pause_withholds_key_until_complete(self):
        self.assertEqual(self.trial(1)["state"], "paused")
        self.assertFalse((self.out / "blind.json").exists())
        self.assertNotIn("blind_order", json.loads((self.out / "private.json").read_text()))
        with self.assertRaises(ValueError):
            prepare(self.out)
        self.complete()
        self.assertTrue((self.out / "blind.json").is_file())

    def test_blocked_or_interrupted_runs_cannot_be_revealed(self):
        families = {"ask": [[{"request": "review", "grader": "review", "forbidden": ["stop"]}]]}
        for state, reply in (("blocked", "stop"), ("interrupted", "")):
            path = self.out / state
            result = run(path, {"native": ""}, families, lambda _: {"response": reply}, 1)
            self.assertEqual(result["state"], state)
            self.assertFalse((path / "blind.json").exists())
            with self.assertRaises(ValueError):
                prepare(path)

    def test_tampered_checkpoint_cannot_supply_a_new_key(self):
        save(self.sheet, self.complete())
        path = self.out / "private.json"
        log = json.loads(path.read_text())
        log["blind_order"].reverse()
        save(path, log)
        with self.assertRaises(ValueError):
            reveal(self.out)
        self.assertFalse(self.final.exists())

    def test_review_is_separate_and_first_judgments_survive(self):
        rows = self.complete()
        self.assertNotEqual(rows[0]["id"], rows[1]["id"])
        self.assertEqual(set(rows[0]), {"id", "case", "trial", "response", "verdict", "reason"})
        before = {f: f.read_bytes() for f in self.out.iterdir() if f != self.sheet}
        with self.assertRaises(ValueError):
            prepare(self.out)
        save(self.sheet, rows)
        judgments = reveal(self.out)
        self.assertEqual(set(judgments), {"released/ask.1.1/1", "native/ask.1.1/1"})
        self.assertEqual({v["verdict"] for v in judgments.values()}, {"partial"})
        self.assertEqual(before, {f: f.read_bytes() for f in before})
        self.assertEqual(reveal(self.out), judgments)
        first = self.final.read_bytes()
        rows[0]["verdict"] = "pass"
        save(self.sheet, rows)
        with self.assertRaises(ValueError):
            reveal(self.out)
        self.assertEqual(self.final.read_bytes(), first)

    def test_reject_stale_duplicate_incomplete_or_edited_evidence(self):
        rows = self.complete()
        other = self.complete(self.out / "other")
        for changed in (other, rows[::-1], rows[:1], rows + rows, [rows[0]] * 2,
                        [None, rows[1]], [dict(rows[0], reason=" "), rows[1]],
                        [dict(rows[0], verdict="maybe"), rows[1]],
                        [dict(rows[0], response="altered"), rows[1]]):
            save(self.sheet, changed)
            with self.assertRaises(ValueError):
                reveal(self.out)
            self.assertFalse(self.final.exists())
        save(self.sheet, rows)
        save(self.out / "blind.json", [])
        with self.assertRaises(ValueError):
            reveal(self.out)

    def test_linked_review_is_refused(self):
        self.trial(2)
        self.sheet.symlink_to(self.out / "private.json")
        with self.assertRaises(ValueError):
            prepare(self.out)
        with self.assertRaises(ValueError):
            reveal(self.out)
