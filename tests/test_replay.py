import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import Mock, patch

from regression_lab import engine, replay


class ReplayTests(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.out = Path(folder.name)
        self.arms = {"native": "", "new": "rules"}
        self.cases = {"one": [[dict(request="first", exact_answer="ok"),
                               dict(request="next", exact_answer="ok")]]}
        self.runner = Mock(side_effect=[{"response": s, "usage": {"input_tokens": 1}}
                                        for s in ["bad", "ok"] + ["ok"] * 6])
        self.private = self.out / "private.json"
        self.summary = self.out / "summary.json"

    def complete(self):
        engine.run(self.out, self.arms, self.cases, self.runner, 1)
        return engine.run(self.out, self.arms, self.cases, self.runner, 7)

    def test_replay_preserves_resumed_history_repeats_and_evidence(self):
        with patch("time.monotonic", side_effect=range(16)):
            self.assertEqual(self.complete()["seconds"], 8)
        def snapshot():
            return {p.name: p.read_bytes() for p in self.out.iterdir()}
        original = snapshot()
        with patch("subprocess.Popen", side_effect=AssertionError):
            self.assertEqual(replay.verify(self.out, self.arms, self.cases), 8)
        self.assertEqual(snapshot(), original)

    def test_changed_prompt_grading_or_schedule(self):
        self.complete()
        for args in (dict(repeat=False), dict(judge=lambda *_: ("pass", "new reason")),
                     dict(raw=True)):
            with self.subTest(args=args), self.assertRaises(ValueError):
                replay.verify(self.out, self.arms, self.cases, **args)
        self.cases["one"][0][1]["request"] = "different"
        with self.assertRaises(ValueError):
            replay.verify(self.out, self.arms, self.cases)

    def test_partial_corrupt_and_inconsistent_evidence(self):
        engine.run(self.out, self.arms, self.cases, self.runner, 1)
        with self.assertRaises(ValueError):
            replay.verify(self.out, self.arms, self.cases)
        self.complete()
        for file, field, value in ((self.private, "checksum", ""), (self.summary, "tokens", {}),
                                   (self.summary, "calls", 7)):
            original = file.read_text()
            file.write_text(json.dumps({**json.loads(original), field: value}))
            with self.assertRaises(ValueError):
                replay.verify(self.out, self.arms, self.cases)
            file.write_text(original)

    def test_trusted_pre_schema_pilot(self):
        summary = self.complete()
        saved = json.loads(self.private.read_text())
        fields = ("signature", "cli", "command", "arms", "answers", "interruptions")
        self.private.write_text(json.dumps({key: saved[key] for key in fields}))
        for key in ("schema", "version", "signature", "project", "protocol", "vs_released_first"):
            del summary[key]
        self.summary.write_text(json.dumps(summary))
        self.assertEqual(replay.verify(self.out, self.arms, self.cases), 8)
        del summary["by_family"]
        self.summary.write_text(json.dumps(summary))
        self.assertEqual(replay.verify(self.out, self.arms, self.cases), 8)
