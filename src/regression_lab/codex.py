"""Explicit, isolated Codex execution. No API fallback."""
from dataclasses import dataclass, field
import json
import os
import subprocess
import tempfile


COMMAND = ("codex", "exec", "--ephemeral", "--ignore-user-config", "--skip-git-repo-check",
           "--no-read-memories", "--no-subagents", "--web-search", "disabled", "--sandbox", "read-only",
           "--disable", "plugins", "--disable", "shell_tool", "--disable", "shell_snapshot",
           "--disable", "apps", "--disable", "enable_mcp_apps", "--disable", "hooks",
           "--model", "gpt-6.3-astra", "--effort", "low", "--json", "-")


def _environment():
    env = os.environ.copy()
    for key in ("OPENAI_API_KEY", "CODEX_API_KEY", "CODEX_ACCESS_TOKEN"):
        env.pop(key, None)
    return env


def chatgpt_cli():
    env = _environment()
    status = subprocess.check_output(["codex", "login", "status"], text=True,
                                     stderr=subprocess.STDOUT, env=env)
    if "Logged in using ChatGPT" not in status.splitlines():
        raise SystemExit("Requires Codex signed in with ChatGPT")
    return subprocess.check_output(["codex", "--version"], text=True, env=env).strip()


@dataclass(frozen=True)
class CodexRunner:
    """ChatGPT-only callable. Record cli and command with the experiment."""

    cli: str = field(init=False, default_factory=chatgpt_cli)
    command: tuple = field(init=False, default=COMMAND)

    def __call__(self, prompt):
        return codex(prompt, expected_cli=self.cli)


def codex(prompt, *, expected_cli=None):
    version = chatgpt_cli()
    if expected_cli is not None and version != expected_cli:
        raise ValueError("Codex version changed during the experiment")
    with tempfile.TemporaryDirectory() as work:
        result = subprocess.run(COMMAND, input=prompt, cwd=work, text=True, capture_output=True,
                                check=True, timeout=160, env=_environment())
    events = [json.loads(line) for line in result.stdout.splitlines()]
    items = [e["item"] for e in events if e["type"] in ("item.started", "item.completed")]
    if any(i["type"] not in ("agent_message", "reasoning", "todo_list") for i in items):
        raise ValueError("Unexpected tool event")
    messages = [e["item"]["text"] for e in events if e["type"] == "item.completed"
                and e["item"]["type"] == "agent_message"]
    if not events or events[-1]["type"] != "turn.completed" or not messages:
        raise ValueError("Incomplete model turn")
    return {"response": messages[-1], "usage": events[-1].get("usage")}
