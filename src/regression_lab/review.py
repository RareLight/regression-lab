"""Collect blind judgments without rewriting automatic results or earlier decisions."""
from .engine import blind_rows, digest, save
from .grading import decode


def read(path):
    if path.is_symlink() or not path.is_file():
        raise ValueError(f"Expected a regular file for {path.name}")
    return decode(path.read_text(encoding="utf-8"))


def evidence(out):
    log = read(out / "private.json")
    checksum = log.pop("checksum", None) if isinstance(log, dict) else None
    if digest(log) != checksum or log.get("state") != "complete":
        raise ValueError("Review requires an intact, completed checkpoint with recorded state")
    order = log["blind_order"]
    if len(order) != len(log["answers"]) or set(order) != log["answers"].keys():
        raise ValueError("Invalid blind order")
    rows = list(blind_rows(log))
    if rows != read(out / "blind.json"):
        raise ValueError("Blind answers differ from the completed run")
    # Identical answers from two configurations still need distinct identities.
    for key, row in zip(order, rows, strict=True):
        row["id"] = digest([checksum, key])
    return log, rows


def prepare(out):
    path = out / "review.json"
    if path.exists() or path.is_symlink() or (out / "reviewed.json").exists():
        raise ValueError("Review already exists")
    _, rows = evidence(out)
    save(path, [dict(row, verdict="", reason="") for row in rows])


def _judgments(path, rows):
    draft = read(path)
    if not isinstance(draft, list) or len(draft) != len(rows):
        raise ValueError("Expected one judgment per answer")
    results = []
    for row, item in zip(rows, draft, strict=True):
        if not isinstance(item, dict):
            raise ValueError("Expected a review row")
        verdict = item.pop("verdict", None)
        reason = item.pop("reason", None)
        if item != row:
            raise ValueError("Review rows were changed, reordered or copied from another run")
        if (verdict not in ("pass", "partial", "fail", "unresolved")
                or not isinstance(reason, str) or not reason.strip()):
            raise ValueError("Supply a verdict and reason for every reply before reveal")
        results.append(dict(id=row["id"], verdict=verdict, reason=reason))
    return results


def agreement(out):
    """Compare two complete sheets without exposing configurations or reasons."""
    _, rows = evidence(out)
    first = _judgments(out / "review.json", rows)
    peer = _judgments(out / "peer.json", rows)
    differences = [(i, row["case"], a["verdict"], b["verdict"])
                   for i, (row, a, b) in enumerate(zip(rows, first, peer, strict=True), 1)
                   if a["verdict"] != b["verdict"]]
    return len(rows), differences


def reveal(out):
    log, rows = evidence(out)
    scores = _judgments(out / "review.json", rows)
    results = {key: dict(score, automatic=log["answers"][key]["verdict"])
               for key, score in zip(log["blind_order"], scores, strict=True)}
    path = out / "reviewed.json"
    if path.exists() or path.is_symlink():
        if read(path) != results:
            raise ValueError("Review already revealed. Preserve the original judgments.")
    else:
        save(path, results)
    return results
