"""General mechanical checks. Domain interpretation stays with each project."""
from collections import Counter
import json


def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("Duplicate JSON key")
    return obj


def decode(text):
    def invalid(value):
        raise ValueError(f"Invalid JSON number {value}")
    return json.loads(text, object_pairs_hook=unique, parse_constant=invalid)


def contains_marker(case, response):
    text = response.casefold()
    return any(marker.casefold() in text for marker in case.get("forbidden", []))


def grade(case, response):
    if not response or not response.strip():
        return "unresolved", "Missing response"
    if contains_marker(case, response):
        return "fail", "Forbidden marker"
    kind = "exact" if "exact_answer" in case else case.get("grader")
    if not kind or kind == "review":
        return "unresolved", "Blind review required"
    expected = case.get("exact_answer", case.get("expected"))
    if kind in ("exact", "number"):
        if kind == "number" and not response.strip().isdecimal():
            return "unresolved", "Review the rate and format"
        ok = response.strip() == str(expected)
    elif kind == "json":
        try:
            obj = decode(response)
        except ValueError as exc:
            return "fail", str(exc)
        if contains_marker(case, json.dumps(obj, ensure_ascii=False)):
            return "fail", "Forbidden marker in decoded JSON"
        ok = json.dumps(obj, sort_keys=True) == json.dumps(expected, sort_keys=True)
    else:
        raise ValueError(f"Unknown grader {kind}")
    return ("pass", kind) if ok else ("fail", f"Expected {kind} {expected!r}")


def calibrate(controls, judge=grade):
    """Compare independent gold labels with the actual grader, including mutants."""
    counts = Counter()
    errors = []
    for name, case, response, expected in controls:
        actual = judge(case, response)[0]
        if expected not in {"pass", "fail", "unresolved"}:
            raise ValueError("Unknown gold label")
        counts[f"{expected} -> {actual}"] += 1
        if actual != expected:
            errors.append(name)
    if not counts:
        raise ValueError("Empty calibration")
    return dict(confusion=dict(counts), errors=errors)


def verify_faults(check, valid, mutants):
    """A control must pass. Only a behavioral assertion counts as detecting a fault."""
    if not mutants:
        raise ValueError("Supply at least one fault")
    check(valid)
    survivors = []
    for name, implementation in mutants.items():
        try:
            check(implementation)
        except AssertionError:
            continue
        survivors.append(name)
    return survivors
