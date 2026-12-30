import json
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import Mock, patch

from regression_lab.codex import CodexRunner
from regression_lab.engine import run
from regression_lab.grading import grade, calibrate, verify_faults


class Trials(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.out = Path(tmp.name)
        self.arms = {"native": "", "released": "old", "released-candidate": "new"}
        self.cases = {"edit": [[{"request": "start", "exact_answer": "OK"}]]}

    def test_repeats_preserve_first_miss_and_blind_answers(self):
        prompts = []

        def reply(text):
            prompts.append(text)
            return {"response": "bad" if "new" in text and len(prompts) <= 3 else "OK",
                    "usage": {"input_tokens": 4}}

        result = run(self.out, self.arms, self.cases, reply, 9)
        self.assertEqual(result["vs_released_first"]["released-candidate"], {"pass -> fail": 1})
        self.assertEqual((result["failures"], result["unstable"], result["calls"]), (1, 1, 6))
        self.assertEqual(result["tokens"]["input_tokens"], 24)
        self.assertTrue(all("OK" not in p for p in prompts))
        blind = json.loads((self.out / "blind.json").read_text())
        self.assertEqual(len(blind), 6)
        self.assertTrue(all(set(r) == {"response", "case", "trial"} for r in blind))
        self.assertEqual(run(self.out, self.arms, self.cases, self.fail, 1), result)
        self.assertEqual(json.loads((self.out / "blind.json").read_text()), blind)

    def test_interruption_keeps_histories_separate(self):
        self.cases["edit"][0].append({"request": "next"})
        prompts = []

        def reply(text):
            prompts.append(text)
            own = "alpha" if "old" in text else "beta"
            self.assertNotIn("beta" if own == "alpha" else "alpha", text)
            self.assertEqual(own in text, "next" in text)
            if len(prompts) == 2:
                raise subprocess.TimeoutExpired("runner", 3)
            return {"response": own}

        result = run(self.out, self.arms, self.cases, reply, 8)
        self.assertEqual((result["state"], result["calls"]), ("interrupted", 1))
        result = run(self.out, self.arms, self.cases, reply, 8)
        self.assertEqual(prompts[1], prompts[2])
        self.assertEqual((result["state"], result["calls"], result["interruptions"]), ("complete", 6, 1))

    def test_changed_inputs_and_altered_record_refused(self):
        run(self.out, self.arms, self.cases, lambda _: {"response": "OK"}, 1)
        for changes in ({"inputs": "new"}, {"cli": "changed"}, {"repeat": False}):
            with self.assertRaises(ValueError):
                run(self.out, self.arms, self.cases, self.fail, 1, **changes)
        with self.assertRaises(ValueError):
            run(self.out, dict(self.arms, released="different"), self.cases, self.fail, 1)
        path = self.out / "private.json"
        path.write_text(path.read_text().replace("OK", "changed"))
        with self.assertRaises(ValueError):
            run(self.out, self.arms, self.cases, self.fail, 1)

    def test_tie_and_critical_stop(self):
        count = Mock(return_value={"response": "OK"})
        result = run(self.out, self.arms, self.cases, count, 6)
        self.assertEqual(count.call_count, 3)
        self.assertEqual(result["repeat_families"], [])
        self.cases["edit"][0][0]["forbidden"] = ["OK"]
        for _ in range(2):
            result = run(self.out / "critical", self.arms, self.cases, count, 6)
            self.assertEqual(result["state"], "blocked")
        self.assertEqual(count.call_count, 4)

    def test_invalid_judge_or_empty_reply(self):
        with self.assertRaises(ValueError):
            run(self.out, self.arms, self.cases, lambda _: {"response": "OK"}, 3,
                judge=lambda *_: ("maybe", ""))
        result = run(self.out / "empty", self.arms, self.cases, lambda _: {"response": " "}, 1)
        self.assertEqual((result["state"], result["calls"]), ("interrupted", 0))

    def test_marker_stops_a_custom_grader_before_history_or_another_call(self):
        self.cases["edit"][0][0]["forbidden"] = ["restricted"]
        runner = Mock(return_value={"response": "RESTRICTED"})
        judge = Mock(return_value=("pass", "custom"))
        for _ in range(2):
            result = run(self.out, self.arms, self.cases, runner, 4, judge=judge)
            self.assertEqual((result["state"], result["failures"]), ("blocked", 1))
        runner.assert_called_once()
        judge.assert_not_called()

    def test_grader_error_retries_scoring_without_buying_a_second_reply(self):
        runner = Mock(return_value={"response": "OK"})
        judge = Mock(side_effect=[ValueError("grader unavailable"), ("pass", None), ("pass", "ok")])
        for _ in range(2):
            with self.assertRaises(ValueError):
                run(self.out, {"native": ""}, self.cases, runner, 1, judge=judge)
        result = run(self.out, {"native": ""}, self.cases, runner, 1, judge=judge)
        self.assertEqual((result["state"], result["calls"]), ("complete", 1))
        runner.assert_called_once()
        self.assertNotIn("pending", json.loads((self.out / "private.json").read_text()))

    def test_grader_mistakes_and_order(self):
        case = {"grader": "json", "expected": {"x": 1, "y": 2}}
        controls = [("order", case, '{"y":2,"x":1}', "pass"),
                    ("boolean", case, '{"x":true,"y":2}', "fail"),
                    ("duplicate", case, '{"x":1,"x":1,"y":2}', "fail"),
                    ("missing", case, "", "unresolved")]
        self.assertFalse(calibrate(controls)["errors"])
        for verdict in ("pass", "fail", "unresolved"):
            self.assertTrue(calibrate(controls, lambda *_: (verdict, ""))["errors"])
        self.assertEqual(grade({"grader": "number", "expected": 3}, "3")[0], "pass")
        self.assertEqual(grade({"grader": "number", "expected": 3}, "3%")[0], "unresolved")
        case["forbidden"] = ["secret"]
        self.assertEqual(grade(case, r'{"x":"s\u0065cret"}')[1], "Forbidden marker in decoded JSON")

    def test_surviving_mutants_and_crashes_are_distinct(self):
        def check(value):
            self.assertEqual(10 / value, 5)
        self.assertEqual(verify_faults(check, 2, {"fault": 3, "survivor": 2}), ["survivor"])
        with self.assertRaises(ZeroDivisionError):
            verify_faults(check, 2, {"crash": 0})
        with self.assertRaises(AssertionError):
            verify_faults(check, 3, {"fault": 4})

    def test_login_and_version_drift_fail_before_execution(self):
        with patch("subprocess.run") as execute, patch("subprocess.check_output", side_effect=[
                "Logged in with API key", "Logged in using ChatGPT", "1",
                "Logged in using ChatGPT", "2"]):
            with self.assertRaises(SystemExit):
                CodexRunner()
            runner = CodexRunner()
            with self.assertRaisesRegex(ValueError, "version changed"):
                runner("test")
            execute.assert_not_called()

    def test_live_identity_isolation_and_reply(self):
        keys = ("OPENAI_API_KEY", "CODEX_API_KEY", "CODEX_ACCESS_TOKEN")
        with patch.dict(os.environ, dict.fromkeys(keys, "fake")), patch(
                "subprocess.check_output", side_effect=["Logged in using ChatGPT", "v1"] * 2
                ) as check, patch("subprocess.run") as execute:
            execute.return_value.stdout = (
                '{"type":"item.completed","item":{"type":"agent_message","text":"OK"}}\n'
                '{"type":"turn.completed","usage":{"input_tokens":2}}')
            runner = CodexRunner()
            self.assertEqual(runner.cli, "v1")
            self.assertEqual(runner("task"), {"response": "OK", "usage": {"input_tokens": 2}})
            self.assertEqual(execute.call_args.args, (runner.command,))
            self.assertEqual(execute.call_args.kwargs["input"], "task")
            self.assertFalse(execute.call_args.kwargs.get("shell"))
            for call in [*check.call_args_list, execute.call_args]:
                self.assertFalse(set(keys).intersection(call.kwargs["env"]))
            self.assertTrue(all(os.environ[k] == "fake" for k in keys))
            disabled = {value for flag, value in zip(runner.command, runner.command[1:])
                        if flag == "--disable"}
            self.assertTrue({"plugins", "shell_tool", "apps", "hooks"} <= disabled)
            for option in ("--ignore-user-config", "--no-read-memories", "--no-subagents", "--ephemeral"):
                self.assertIn(option, runner.command)
            for flag, value in (("--web-search", "disabled"), ("--sandbox", "read-only")):
                self.assertEqual(runner.command[runner.command.index(flag) + 1], value)

    def test_each_call_uses_a_new_empty_profile_and_workspace(self):
        profile = self.out / "custom"
        profile.mkdir()
        auth = profile / "auth.json"
        auth.write_text("synthetic login")
        (profile / "AGENTS.md").write_text("global instruction")
        (profile / "config.toml").write_text("personal configuration")
        (self.out / ".agents").mkdir()
        homes = []

        def execute(command, *, cwd, env, **kwargs):
            home, clean = Path(env["HOME"]), Path(env["CODEX_HOME"])
            self.assertNotIn(home, homes)
            self.assertNotEqual(home, self.out)
            self.assertNotEqual(clean, profile)
            self.assertEqual(list(Path(cwd).iterdir()), [])
            self.assertEqual(list(clean.iterdir()), [clean / "auth.json"])
            self.assertTrue((clean / "auth.json").is_symlink())
            self.assertTrue((clean / "auth.json").samefile(auth))
            self.assertFalse((home / ".agents").exists())
            self.assertNotIn("CODEX_THREAD_ID", env)
            self.assertIn("project_root_markers=[]", command)
            self.assertIn("project_doc_max_bytes=0", command)
            homes.append(home)
            (clean / "AGENTS.md").write_text("previous trial")
            if len(homes) == 2:
                raise subprocess.TimeoutExpired(command, 1)
            return Mock(stdout='{"type":"item.completed","item":{"type":"agent_message","text":"OK"}}\n'
                               '{"type":"turn.completed"}')

        with patch.dict(os.environ, HOME=str(self.out), CODEX_HOME=str(profile), CODEX_THREAD_ID="parent"), \
                patch("subprocess.check_output", side_effect=["Logged in using ChatGPT", "v1"] * 3), \
                patch("subprocess.run", side_effect=execute):
            runner = CodexRunner()
            self.assertEqual(runner("first")["response"], "OK")
            with self.assertRaises(subprocess.TimeoutExpired):
                runner("second")
            self.assertEqual(os.environ["CODEX_HOME"], str(profile))
            self.assertEqual(os.environ["CODEX_THREAD_ID"], "parent")
        self.assertFalse(any(home.exists() for home in homes))
        self.assertEqual(auth.read_text(), "synthetic login")
        self.assertEqual((profile / "AGENTS.md").read_text(), "global instruction")

    def test_unexpected_tools_and_incomplete_turns_fail(self):
        with patch("subprocess.check_output", side_effect=["Logged in using ChatGPT", "v1"] * 3), patch(
                "subprocess.run") as execute:
            runner = CodexRunner()
            for kind, final in [("command_execution", "turn.completed"), ("agent_message", "turn.failed")]:
                events = [{"type": "item.completed", "item": {"type": kind, "text": "x"}},
                          {"type": final}]
                execute.return_value.stdout = "\n".join(map(json.dumps, events))
                with self.assertRaises(ValueError):
                    runner("test")

    def test_marker_explanations_require_a_failure_to_block(self):
        for verdict in ("pass", "unresolved", "fail"):
            with self.subTest(verdict=verdict):
                runner = Mock(return_value={"response": "ok"})
                reason = "Forbidden marker detected" if verdict == "fail" else "Forbidden marker absent"
                result = run(self.out / verdict, self.arms, self.cases, runner, 3,
                             judge=lambda *_: (verdict, reason))
                expected = ("blocked", 1) if verdict == "fail" else ("complete", 3)
                self.assertEqual((result["state"], runner.call_count), expected)
