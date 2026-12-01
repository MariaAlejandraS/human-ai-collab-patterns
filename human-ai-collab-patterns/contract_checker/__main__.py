"""Command-line entry point.

Local use:
    python -m contract_checker --pr tests/fixtures/compliant/pr.json \
        --reviews tests/fixtures/compliant/reviews.json --stage merge

Inside GitHub Actions (see .github/workflows/contract-check.yml) the PR is read
from $GITHUB_EVENT_PATH and its reviews from the GitHub REST API.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.request

from .checker import check, load_json


def _fetch_reviews(repo: str, number: int, token: str) -> list:
    url = f"https://api.github.com/repos/{repo}/pulls/{number}/reviews?per_page=100"
    req = urllib.request.Request(url, headers={
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
    })
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Check human-AI collaboration contracts on a pull request.")
    ap.add_argument("--pr", help="JSON file with the pull_request object")
    ap.add_argument("--reviews", help="JSON file with the list of reviews")
    ap.add_argument("--stage", choices=["pre", "merge"], default="merge")
    ap.add_argument("--config", default="contract_config.json")
    args = ap.parse_args(argv)

    config = load_json(args.config) if os.path.exists(args.config) else {}

    if args.pr:
        pr = load_json(args.pr)
        reviews = load_json(args.reviews) if args.reviews else []
    else:  # GitHub Actions
        event = load_json(os.environ["GITHUB_EVENT_PATH"])
        pr = event["pull_request"]
        token = os.environ.get("GITHUB_TOKEN", "")
        reviews = _fetch_reviews(os.environ["GITHUB_REPOSITORY"], pr["number"], token) if token else []

    report = check(pr, reviews, stage=args.stage, config=config)
    md = report.to_markdown()
    print(md)
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as f:
            f.write(md)
    return 0 if report.passed else 1


if __name__ == "__main__":
    sys.exit(main())
