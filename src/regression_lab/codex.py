"""Explicit, isolated Codex execution. No API fallback."""
import json
import os
import subprocess
import tempfile


COMMAND = ["codex", "exec", "--ephemeral", "--ignore-user-config", "--skip-git-repo-check",
           "--no-read-memories", "--no-subagents", "--web-search", "disabled", "--sandbox", "read-only",
           "--disable", "plugins", "--disable", "shell_tool", "--disable", "shell_snapshot",
           "--disable", "apps", "--disable", "enable_mcp_apps", "--disable", "hooks",
           "--model", "gpt-6.3-astra", "--effort", "low", "--json", "-"]


def chatgpt_cli():
    for key in ("OPENAI_API_KEY", "CODEX_API_KEY", "CODEX_ACCESS_TOKEN"):
        os.environ.pop(key, None)
    status = subprocess.check_output(["codex", "login", "status"], text=True, stderr=subprocess.STDOUT)
    if "Logged in using ChatGPT" not in status.splitlines():
        raise SystemExit("Requires Codex signed in with ChatGPT")
    return subprocess.check_output(["codex", "--version"], text=True).strip()


def codex(prompt):
    chatgpt_cli()
    with tempfile.TemporaryDirectory() as work:
        result = subprocess.run(COMMAND, input=prompt, cwd=work, text=True, capture_output=True,
                                check=True, timeout=160)
    events = [json.loads(line) for line in result.stdout.splitlines()]
    items = [e["item"] for e in events if e["type"] in ("item.started", "item.completed")]
    if any(i["type"] not in ("agent_message", "reasoning", "todo_list") for i in items):
        raise ValueError("Unexpected tool event")
    messages = [e["item"]["text"] for e in events if e["type"] == "item.completed"
                and e["item"]["type"] == "agent_message"]
    if not events or events[-1]["type"] != "turn.completed" or not messages:
        raise ValueError("Incomplete model turn")
    return {"response": messages[-1], "usage": events[-1].get("usage")}
