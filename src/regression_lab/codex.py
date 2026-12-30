"""Explicit, isolated Codex execution. No API fallback."""
from dataclasses import dataclass, field
import json
import os
from pathlib import Path
import subprocess
import tempfile


COMMAND = ("codex", "exec", "--ephemeral", "--ignore-user-config", "--skip-git-repo-check",
           "-c", "project_root_markers=[]", "-c", "project_doc_max_bytes=0",
           "--no-read-memories", "--no-subagents", "--web-search", "disabled", "--sandbox", "read-only",
           "--disable", "plugins", "--disable", "shell_tool", "--disable", "shell_snapshot",
           "--disable", "apps", "--disable", "enable_mcp_apps", "--disable", "hooks",
           "--model", "gpt-6.3-astra", "--effort", "low", "--json", "-")


def _environment():
    env = os.environ.copy()
    for key in ("OPENAI_API_KEY", "CODEX_API_KEY", "CODEX_ACCESS_TOKEN"):
        env.pop(key, None)
    return env


def _trial_environment(root):
    env = _environment()
    source = Path(env.get("CODEX_HOME") or Path.home() / ".codex").absolute()
    home = root / "home"
    profile = home / ".codex"
    profile.mkdir(parents=True)
    # Keep credentials out of checkpoints and never copy the user's configuration.
    auth = source / "auth.json"
    if auth.is_file():
        (profile / "auth.json").symlink_to(auth)
    env.update(HOME=str(home), USERPROFILE=str(home), CODEX_HOME=str(profile))
    for key in ("CODEX_THREAD_ID", "CODEX_SESSION_ID", "CODEX_TOOL_CALL_ID",
                "CODEX_MCP_PARENT_BINDING", "CODEX_MCP_PARENT_PID", "CODEX_APP_TOOLS_PIPE_PATH"):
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

    isolated_profiles = True
    cli: str = field(init=False, default_factory=chatgpt_cli)
    command: tuple = field(init=False, default=COMMAND)

    def __call__(self, prompt):
        return codex(prompt, expected_cli=self.cli)


def codex(prompt, *, expected_cli=None):
    version = chatgpt_cli()
    if expected_cli is not None and version != expected_cli:
        raise ValueError("Codex version changed during the experiment")
    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder).resolve()
        work = root / "work"
        work.mkdir()
        env = _trial_environment(root)
        result = subprocess.run(COMMAND, input=prompt, cwd=work, text=True, capture_output=True,
                                check=True, timeout=160, env=env)
    events = [json.loads(line) for line in result.stdout.splitlines()]
    items = [e["item"] for e in events if e["type"] in ("item.started", "item.completed")]
    if any(i["type"] not in ("agent_message", "reasoning", "todo_list") for i in items):
        raise ValueError("Unexpected tool event")
    messages = [e["item"]["text"] for e in events if e["type"] == "item.completed"
                and e["item"]["type"] == "agent_message"]
    if not events or events[-1]["type"] != "turn.completed" or not messages:
        raise ValueError("Incomplete model turn")
    return {"response": messages[-1], "usage": events[-1].get("usage")}
