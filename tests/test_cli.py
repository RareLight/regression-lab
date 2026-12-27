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
        for key, value in (("extra", 1), ("suites", {"offline": ["padding"]}),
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

    def test_history_requires_matching_protocol(self):
        self.cli("run", "--name", "a")
        self.cli("run", "--name", "b")
        self.assertIn("pass -> pass", self.cli("report", "--name", "b", "--against", "a"))
        self.cli("run", "--suite", "smoke", "--name", "c")
        self.cli("report", "--name", "c", "--against", "a", code=2)
