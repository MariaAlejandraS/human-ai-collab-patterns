"""Contract checker for AI-assisted pull requests.

Each human-AI collaboration pattern used in the structured code review process
is written as a contract with a precondition and a postcondition. This module
checks those contracts against a pull request (PR): its description, which
follows the PR template in .github/pull_request_template.md, and its reviews.

Stages
------
pre    Checked when the PR is opened or edited (preconditions of the review).
merge  Checked before merging (preconditions + postconditions of the review).
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from typing import Iterable

DEFAULT_CONFIG = {
    "min_verified_cases": 2,
    "senior_reviewers": [],
    "senior_label": "senior-approved",
}

PLACEHOLDER = re.compile(r"^\s*(<.*>|-|n/?a|none|tbd|\.\.\.)?\s*$", re.IGNORECASE)


@dataclass
class Result:
    rule: str
    pattern: str
    clause: str  # "precondition" or "postcondition"
    passed: bool
    message: str


@dataclass
class Report:
    stage: str
    results: list[Result] = field(default_factory=list)

    @property
    def passed(self) -> bool:
        return all(r.passed for r in self.results)

    def add(self, *args) -> None:
        self.results.append(Result(*args))

    def to_markdown(self) -> str:
        head = "## Human-AI contract check: " + ("PASSED" if self.passed else "FAILED")
        lines = [head, "", f"Stage: `{self.stage}`", "",
                 "| Rule | Pattern | Clause | Result | Detail |",
                 "| --- | --- | --- | --- | --- |"]
        for r in self.results:
            mark = "pass" if r.passed else "FAIL"
            lines.append(f"| {r.rule} | {r.pattern} | {r.clause} | {mark} | {r.message} |")
        return "\n".join(lines) + "\n"


# ---------------------------------------------------------------- parsing

def _section(body: str, title: str) -> str:
    """Return the text under a '## title' heading, up to the next '## '."""
    m = re.search(rf"^##\s+{re.escape(title)}\s*$(.*?)(?=^##\s|\Z)", body,
                  flags=re.MULTILINE | re.DOTALL | re.IGNORECASE)
    return m.group(1) if m else ""


def _field(text: str, name: str) -> str | None:
    m = re.search(rf"^\s*[-*]?\s*{re.escape(name)}\s*:\s*(.*)$", text,
                  flags=re.MULTILINE | re.IGNORECASE)
    return m.group(1).strip() if m else None


def _checkbox(text: str, label: str) -> bool | None:
    m = re.search(rf"^\s*[-*]\s*\[([ xX])\]\s*{re.escape(label)}", text, flags=re.MULTILINE)
    if not m:
        return None
    return m.group(1).lower() == "x"


def parse_pr_body(body: str) -> dict:
    body = body or ""
    ai = _section(body, "AI involvement")
    risk = _section(body, "Risk")
    ver = _section(body, "Verification")
    cases = [c for c in re.findall(r"^\s*\d+\.\s*(.+)$", ver, flags=re.MULTILINE)
             if not PLACEHOLDER.match(c)]
    return {
        "ai_used": _checkbox(ai, "This PR contains AI-generated code"),
        "ai_parts": _field(ai, "AI-generated parts"),
        "ai_tool": _field(ai, "AI assistant"),
        "risk": (_field(risk, "Risk level") or "").lower().strip() or None,
        "verified_cases": cases,
    }


# ---------------------------------------------------------------- rules

def check(pr: dict, reviews: Iterable[dict], stage: str = "merge",
          config: dict | None = None) -> Report:
    """Check the contracts of a PR.

    pr       {"body": str, "user": {"login": str}, "labels": [{"name": str}]}
             (the shape of the GitHub pull_request object)
    reviews  [{"state": "APPROVED"|..., "user": {"login": str}, "body": str}]
    """
    cfg = {**DEFAULT_CONFIG, **(config or {})}
    rep = Report(stage)
    info = parse_pr_body(pr.get("body") or "")
    author = (pr.get("user") or {}).get("login", "")
    labels = {lab.get("name", "") for lab in pr.get("labels") or []}

    # P1 - transparency: AI involvement must be declared either way.
    declared = info["ai_used"] is not None
    rep.add("P1", "Transparency (Mark AI authorship)", "precondition", declared,
            "AI involvement declared" if declared
            else "Tick or leave the 'This PR contains AI-generated code' box in the template")
    ai_used = bool(info["ai_used"])

    # P2 - if AI was used, say which parts.
    if ai_used:
        ok = bool(info["ai_parts"]) and not PLACEHOLDER.match(info["ai_parts"] or "")
        rep.add("P2", "Transparency (Mark AI authorship)", "precondition", ok,
                "AI-generated parts listed" if ok else "List the files or functions the AI wrote")

    # P3 - Delegation with Verification: >= N edge cases verified by hand.
    if ai_used:
        n = len(info["verified_cases"])
        need = cfg["min_verified_cases"]
        rep.add("P3", "Delegation with Verification", "postcondition", n >= need,
                f"{n} case(s) verified by hand (minimum {need})")

    # P4 - Escalation: risk level declared.
    risk_ok = info["risk"] in {"low", "medium", "high"}
    rep.add("P4", "Escalation", "precondition", risk_ok,
            f"risk level: {info['risk']}" if risk_ok else "Declare 'Risk level: low | medium | high'")

    if stage != "merge":
        return rep

    reviews = list(reviews or [])
    approvals = [r for r in reviews
                 if r.get("state") == "APPROVED" and (r.get("user") or {}).get("login") != author]

    # Q1 - Human-in-the-loop approval: someone other than the author approved.
    rep.add("Q1", "Human-in-the-loop approval", "precondition", bool(approvals),
            f"{len(approvals)} approval(s) by a reviewer other than the author" if approvals
            else "Needs an approving review by someone other than the author")

    # Q2 - AI Proposes, Human Discusses: the decision is recorded.
    def has_decision(r: dict) -> bool:
        m = re.search(r"decision\s*:\s*(\S.*)", r.get("body") or "", flags=re.IGNORECASE)
        return bool(m) and not PLACEHOLDER.match(m.group(1))
    recorded = [r for r in approvals if has_decision(r)]
    rep.add("Q2", "AI Proposes, Human Discusses", "postcondition", bool(recorded),
            "human decision recorded in the approving review" if recorded
            else "The approving review must include 'Decision: <what was decided and why>'")

    # Q3 - Escalation: high-risk changes need a senior reviewer.
    if info["risk"] == "high":
        seniors = set(cfg["senior_reviewers"])
        ok = cfg["senior_label"] in labels or any(
            (r.get("user") or {}).get("login") in seniors for r in approvals)
        rep.add("Q3", "Escalation", "postcondition", ok,
                "senior reviewer approved" if ok
                else f"High-risk change: needs a senior approval or the '{cfg['senior_label']}' label")

    return rep


def load_json(path: str):
    with open(path, encoding="utf-8") as f:
        return json.load(f)
