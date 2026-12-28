"""Synthetic adapter exercised against the 0.3.0 wheel. Keep the deliberate miss."""
from regression_lab import grading


def cases():
    return {"labels": [[{"request": "first", "exact_answer": "007"},
                        {"request": "second", "exact_answer": "008"}]]}


def preflight():
    case = cases()["labels"][0][0]
    if grading.calibrate([("leading zero", case, "7", "fail")])["errors"]:
        raise ValueError("Lost leading zero")


def offline(request):
    return {"response": "Label 007" if request == "first" else "8"}


def grade(case, response):
    verdict, reason = grading.grade(case, response.removeprefix("Label "))
    return verdict, "label check / " + reason


def arms(baseline, candidate):
    return {"native": "", "released": baseline.read_text(),
            "released-candidate": candidate.read_text()}
