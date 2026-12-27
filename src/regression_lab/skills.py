"""Optional helpers for comparing trusted public skill snapshots."""
import json

def source(folder):
    """Supply each shared Markdown reference once, with no version or grading key."""
    if folder.is_symlink() or (folder / "skills").is_symlink():
        raise ValueError("Refusing linked source")
    seen = set()
    parts = []
    for f in sorted((folder / "skills").rglob("*.md")):
        if f.is_symlink() or not f.resolve().is_relative_to(folder.resolve()):
            raise ValueError("Refusing linked source")
        body = f.read_text()
        if body not in seen:
            seen.add(body)
            parts.append(f"--- {f.relative_to(folder)} ---\n{body}")
    if not parts:
        raise ValueError("Empty skill snapshot")
    return "\n".join(parts)


def comparison(released, candidate=None):
    arms = {"native": "", "released": source(released)}
    if candidate:
        rules = source(candidate)
        if rules != arms["released"]:
            arms["released-candidate"] = rules
    return arms


def snapshots(catalog, names, candidate=None):
    arms = {"native": ""}
    for name in names:
        folder = catalog / "plugins" / name
        if json.loads((folder / "plugin.json").read_text())["name"] != name:
            raise ValueError("Wrong catalog entry")
        arms[name] = source(folder)
    arms["both"] = "\n".join(arms[n] for n in names)
    if candidate:
        name = json.loads((candidate / "plugin.json").read_text())["name"]
        if name not in names:
            raise ValueError("Unexpected candidate")
        rules = source(candidate)
        if rules != arms[name]:
            arms[name + "-candidate"] = rules
            arms["both-candidate"] = "\n".join(rules if n == name else arms[n] for n in names)
    return arms
