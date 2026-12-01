# Codebook

## `data/pilot_responses_template.csv`

| Variable | Type | Values | Description |
| --- | --- | --- | --- |
| response_id | string | P001, P002, ... | Anonymous participant id |
| pair_id | string | G01, G02, ... | Anonymous pair id |
| q1_round1_better | category | attempt1, attempt2, same | Item Q1 |
| q2_round2_better | category | attempt1, attempt2, same | Item Q2 |
| q3_round3_better | category | attempt1, attempt2, same | Item Q3 |
| q4_usefulness | integer | 1-5 | Item Q4 |
| q5_trust | integer | 1-5 | Item Q5 |
| q6_understanding | integer | 1-5 | Item Q6 |
| q7_comments | text | free | Item Q7 |

## `data/review_metrics_template.csv`

| Variable | Type | Description |
| --- | --- | --- |
| pr_id | string | Anonymous pull request id |
| team | category | team_a, team_b |
| period | category | baseline, intervention |
| ai_generated | boolean | PR declares AI-generated code |
| risk_level | category | low, medium, high |
| defects_found_in_review | integer | Defects reported by reviewers before merge |
| rework_commits | integer | Commits added after the first review |
| review_time_hours | float | Hours from PR opened to approval |
| review_comments | integer | Number of review comments |
| comments_citing_criteria | integer | Comments that cite a shared criterion |
| contract_check_passed | boolean | Result of the contract checker at merge |
