# Escalation

**Typical phase:** Requirements, support

The AI handles routine items and passes risky ones to a person. Complementary human-in-the-loop pattern; contract proposed by the authors.

## Contract

| Clause | Condition |
| --- | --- |
| Precondition | Risk criteria are defined, and each item is classified as low, medium or high risk. |
| Postcondition | Every high-risk item is handled by a person (in code review, a senior reviewer). |

If either clause fails, the pattern was not followed, even if the result looks good.

## System instructions (copy into Google AI Studio, ChatGPT or Copilot)

```text
Classify each change I show you as low, medium or high risk, using these criteria:
- high: touches security, payments, personal data or production configuration;
- medium: changes business logic or public interfaces;
- low: formatting, renaming, documentation or tests only.
Explain the classification in one line. For high-risk changes, say explicitly:
"Escalate to a senior reviewer."
```

## Use in the structured code review process

In code review: the PR declares "Risk level"; high-risk PRs need a senior approval or the "senior-approved" label (rules P4 and Q3).
