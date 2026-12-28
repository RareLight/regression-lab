"""Exercise archived callers and results against the installed wheel."""
import json
import os
from pathlib import Path
import runpy
import shutil
import subprocess
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from regression_lab import __version__, replay


FIXTURES = Path(__file__).resolve().parent / "compat"


class Compatibility(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.project = Path(tmp.name).resolve()
        self.root = self.project / "evaluations"
        self.root.mkdir()
        self.suite = self.root / "suite.json"
        self.old = self.root / "runs" / "old"
        self.old.mkdir(parents=True)

    def cli(self, *args, code=0):
        result = subprocess.run(["regression", *args], cwd=self.project, capture_output=True,
                                text=True, timeout=20)
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        return result.stdout

    def upgrade(self, fixture):
        shutil.copyfile(FIXTURES / fixture, self.suite)
        spec = json.loads(self.suite.read_text())
        self.cli("validate", code=2)
        spec["framework"] = __version__
        self.suite.write_text(json.dumps(spec))
        self.cli("validate")

    def check_summary(self, version):
        saved = self.old / "summary.json"
        shutil.copyfile(FIXTURES / f"report-{version}.json", saved)
        original = saved.read_bytes()
        report = self.cli("report", "--name", "old")
        self.assertIn(f"Regression Lab {version}.0", report)
        self.assertEqual(saved.read_bytes(), original)
        current = json.loads((self.root / "runs/latest/summary.json").read_text())
        for key, value in json.loads(original).items():
            if key in {"protocol", "signature", "version", "seconds"}:
                continue
            if key == "by_family":
                for name in value:
                    del value[name]["seconds"]
                    del current[key][name]["seconds"]
            self.assertEqual(json.dumps(current[key], sort_keys=True), json.dumps(value, sort_keys=True), key)
        return report

    def test_declarative_01_and_historical_report(self):
        shutil.copyfile(FIXTURES.parents[1] / "examples/parcel/parcel.py", self.project / "parcel.py")
        self.upgrade("parcel-0.1.json")
        self.cli("run", "--offline")
        self.assertIn("boundary.2.1 — local pass", self.check_summary("0.1"))

    def test_adapter_03_history_replay_and_resume(self):
        adapter = self.root / "lab.py"
        shutil.copyfile(FIXTURES / "lab.py", adapter)
        self.upgrade("adapter-0.3.json")
        self.cli("run", "--offline", "--limit", "1", code=2)
        self.cli("resume", code=1)
        self.assertIn("labels.1.2 — local fail", self.check_summary("0.3"))
        hooks = runpy.run_path(str(adapter))
        checkpoint = self.old / "private.json"
        shutil.copyfile(FIXTURES / "synthetic-0.3.json", checkpoint)
        original = checkpoint.read_bytes()
        with patch("subprocess.Popen", side_effect=AssertionError):
            for directory in (self.root / "runs/latest", self.old):
                count = replay.verify(directory, {"local": ""}, hooks["cases"](),
                                      raw=True, judge=hooks["grade"])
                self.assertEqual(count, 2)
            with self.assertRaises(ValueError):
                replay.verify(self.old, {"local": ""}, hooks["cases"](), raw=True)
        self.assertEqual(checkpoint.read_bytes(), original)
        shutil.copyfile(FIXTURES / "plan-0.3.json", self.old / "plan.json")
        self.cli("resume", "--name", "old", code=2)
        self.assertEqual(checkpoint.read_bytes(), original)
        self.cli("report", "--against", "old", code=2)

    def test_adapter_03_comparison_hooks_without_a_live_service(self):
        from contextlib import redirect_stdout
        from io import StringIO
        from regression_lab import cli, grading

        shutil.copyfile(FIXTURES / "lab.py", self.root / "lab.py")
        self.upgrade("adapter-0.3.json")
        before, after = self.project / "before", self.project / "after"
        before.write_text("old rules")
        after.write_text("new rules")
        args = ["regression", "compare", "--live", "--baseline", str(before), "--candidate", str(after)]
        prompts = []

        def respond(prompt):
            prompts.append(prompt)
            return {"response": "008" if "second" in prompt else "007"}

        with patch("sys.argv", args), patch("subprocess.Popen", side_effect=AssertionError), \
                patch.object(cli, "CodexRunner") as create, redirect_stdout(StringIO()), \
                patch.object(grading, "calibrate", wraps=grading.calibrate) as calibrate:
            create.return_value.cli = "synthetic"
            create.return_value.command = ("synthetic",)
            create.return_value.side_effect = respond
            previous = Path.cwd()
            try:
                os.chdir(self.project)
                self.assertEqual(cli.main(), 0)
            finally:
                os.chdir(previous)
            calibrate.assert_called_once()
        self.assertEqual(len(prompts), 6)
        for rules in ("old rules", "new rules"):
            self.assertEqual(sum(rules in prompt for prompt in prompts), 2)
        self.assertTrue(all("008" not in prompt and "exact_answer" not in prompt for prompt in prompts))
