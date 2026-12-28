import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


class Command(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.project = Path(tmp.name) / "unrelated"
        example = Path(__file__).resolve().parents[1] / "examples/parcel"
        shutil.copytree(example, self.project, ignore=shutil.ignore_patterns("runs"))
        self.file = self.project / "evaluations/suite.json"

    def cli(self, *args, code=0):
        result = subprocess.run(["regression", *args], cwd=self.project,
                                text=True, capture_output=True, timeout=20)
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        return result.stdout

    def test_independent_cli(self):
        self.cli("validate")
        self.assertIn("paused", self.cli("run", "--limit", "1", code=2))
        self.assertIn("4 completed", self.cli("resume"))
        self.assertEqual(self.cli("report"), self.cli("resume"))
        self.cli("run", code=2)
        self.cli("run", "--suite", "targeted", "--focus", "padding", "--name", "focused")
        self.cli("run", "--suite", "release", "--name", "all")
        self.cli("compare", code=2)
        self.cli("run", "--live", "--name", "unsafe", code=2)

    def test_fault_and_execution_error(self):
        program = self.project / "parcel.py"
        program.write_text(program.read_text().replace("> 50000", ">= 50000"))
        self.assertIn("boundary.2.1 — local fail", self.cli("run", code=1))
        program.write_text("raise RuntimeError()")
        self.cli("resume", code=2)
        self.assertIn("interrupted", self.cli("run", "--name", "crash", code=2))

    def test_invalid_configuration(self):
        for key, value in (("extra", 1), ("schema", True), ("schema", 1.0),
                           ("suites", {"offline": ["padding"]}),
                           ("inputs", ["missing"]), ("framework", "other"),
                           ("suites", {"offline": ["boundary"], "smoke": ["boundary"],
                                       "release": ["padding"]})):
            with self.subTest(key=key):
                spec = json.loads(self.file.read_text())
                spec[key] = value
                self.file.write_text(json.dumps(spec))
                self.cli("validate", code=2)
                shutil.copyfile(Path(__file__).resolve().parents[1] /
                                "examples/parcel/evaluations/suite.json", self.file)

    def test_invalid_output(self):
        self.cli("run", "--name", "../escape", code=2)
        (self.project / "evaluations/runs").symlink_to(self.project)
        self.cli("run", code=2)

    def test_conflicting_answer_keys_do_not_silently_pick_a_grader(self):
        spec = json.loads(self.file.read_text())
        turn = spec["cases"]["padding"][0][0]
        turn.update(grader="json", expected=9)
        self.file.write_text(json.dumps(spec))
        self.cli("validate", code=2)
        self.cli("run", code=2)
        self.assertFalse((self.file.parent / "runs").exists())

    def test_history_rejects_an_unknown_result_schema(self):
        self.cli("run")
        saved = self.file.parent / "runs/latest/summary.json"
        summary = json.loads(saved.read_text())
        summary["schema"] = 2
        saved.write_text(json.dumps(summary))
        self.cli("report", code=2)

    def test_history_requires_matching_protocol(self):
        self.cli("run", "--name", "a")
        self.cli("run", "--name", "b")
        self.assertIn("pass -> pass", self.cli("report", "--name", "b", "--against", "a"))
        self.cli("run", "--suite", "smoke", "--name", "c")
        self.cli("report", "--name", "c", "--against", "a", code=2)

    def test_review_is_offline_and_does_not_override_automatic_results(self):
        spec = json.loads(self.file.read_text())
        turn = spec["cases"]["padding"][0][0]
        turn["grader"] = "review"
        self.file.write_text(json.dumps(spec))
        self.cli("validate", code=2)
        del turn["exact_answer"]
        self.file.write_text(json.dumps(spec))
        self.cli("validate")
        self.cli("run", "--suite", "targeted", "--focus", "padding", code=1)
        self.cli("review", "--live", code=2)
        self.cli("review")
        self.cli("reveal", code=2)
        sheet = self.file.parent / "runs/latest/review.json"
        rows = json.loads(sheet.read_text())
        rows[0].update(verdict="partial", reason="Correct class, insufficient explanation")
        sheet.write_text(json.dumps(rows))
        self.file.unlink()  # Reading a review never imports the project or calls the runner.
        self.assertIn("automatic unresolved · review partial", self.cli("reveal", code=1))
        self.assertIn("local unresolved", self.cli("report"))

    def test_manual_pass_cannot_clear_a_failed_check(self):
        spec = json.loads(self.file.read_text())
        spec["cases"]["padding"][0][0]["exact_answer"] = "wrong"
        self.file.write_text(json.dumps(spec))
        self.cli("run", "--suite", "targeted", "--focus", "padding", code=1)
        self.cli("review")
        sheet = self.file.parent / "runs/latest/review.json"
        rows = json.loads(sheet.read_text())
        rows[0].update(verdict="pass", reason="Disagree with the reference")
        sheet.write_text(json.dumps(rows))
        self.assertIn("automatic fail · review pass", self.cli("reveal", code=1))

    def test_agreement_is_blind_and_keeps_both_sheets(self):
        self.cli("run", "--suite", "targeted", "--focus", "padding")
        self.cli("review")
        directory = self.file.parent / "runs/latest"
        first, peer = directory / "review.json", directory / "peer.json"
        rows = json.loads(first.read_text())
        rows[0].update(verdict="pass", reason="First private note")
        first.write_text(json.dumps(rows))
        self.cli("agreement", code=2)
        rows[0].update(verdict="partial", reason="Second private note")
        peer.write_text(json.dumps(rows))
        saved = {p: p.read_bytes() for p in directory.iterdir()}
        self.cli("agreement", "--live", code=2)
        output = self.cli("agreement", code=1)
        self.assertIn("0/1 matching verdicts", output)
        self.assertIn("Row 1 · padding.1.1 · pass / partial", output)
        for hidden in ("local", "private note", rows[0]["response"], rows[0]["id"]):
            self.assertNotIn(hidden, output)
        self.assertEqual(saved, {p: p.read_bytes() for p in directory.iterdir()})
        rows[0]["verdict"] = "pass"
        peer.write_text(json.dumps(rows))
        self.assertIn("1/1 matching verdicts", self.cli("agreement"))
        rows[0]["id"] = "stale"
        peer.write_text(json.dumps(rows))
        self.cli("agreement", code=2)
