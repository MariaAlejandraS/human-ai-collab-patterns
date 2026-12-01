# Code review metrics

| Metric | How it is measured | Source |
| --- | --- | --- |
| Defects found in review | Review comments labeled as defects before merge | Pull request reviews |
| Rework per PR | Commits added after the first review | Repository history |
| Review time | Hours from PR opened to approval | Pull request timeline |
| Use of shared criteria | Review comments that cite a criterion of the team's list | Review comments |
| Contract compliance | Result of `python -m contract_checker` at merge | GitHub Actions |
| Trust and usefulness | Short survey, 1-5 scale (Jiang et al., 2024) | Survey |
| Collaboration | Semi-structured interviews | `interview_guide.md` |

**Baseline:** the same metrics are collected during the weeks before the intervention.
