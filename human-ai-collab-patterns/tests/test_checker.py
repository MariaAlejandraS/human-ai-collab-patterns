import json
from pathlib import Path

import pytest

from contract_checker import check

FX = Path(__file__).parent / "fixtures"
CFG = {"min_verified_cases": 2, "senior_reviewers": [], "senior_label": "senior-approved"}


def run(name, stage="merge"):
    pr = json.loads((FX / name / "pr.json").read_text(encoding="utf-8"))
    reviews = json.loads((FX / name / "reviews.json").read_text(encoding="utf-8"))
    return check(pr, reviews, stage=stage, config=CFG)


def failed(report):
    return {r.rule for r in report.results if not r.passed}


@pytest.mark.parametrize("name,expected_failures", [
    ("compliant", set()),
    ("no_ai", set()),
    ("high_risk_senior", set()),
    ("missing_decision", {"Q2"}),
    ("self_approval", {"Q1", "Q2"}),
    ("undeclared_ai", {"P1", "P4"}),
    ("unverified_ai", {"P3"}),
    ("high_risk_no_senior", {"Q3"}),
])
def test_contracts(name, expected_failures):
    assert failed(run(name)) == expected_failures


def test_pre_stage_ignores_reviews():
    rep = run("missing_decision", stage="pre")
    assert rep.passed
    assert not any(r.rule.startswith("Q") for r in rep.results)


def test_markdown_report_mentions_status():
    assert "FAILED" in run("missing_decision").to_markdown()
    assert "PASSED" in run("compliant").to_markdown()
