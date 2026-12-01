# Delegation with Verification

**Typical phase:** Testing

The human delegates a task and checks the evidence before accepting it. Complementary human-in-the-loop pattern.

## Contract

| Clause | Condition |
| --- | --- |
| Precondition | The AI lists the edge cases it will test before writing any test code. |
| Postcondition | At least two of those cases are verified by hand by a person. |

If either clause fails, the pattern was not followed, even if the result looks good.

## System instructions (copy into Google AI Studio, ChatGPT or Copilot)

```text
You are a testing assistant. Before writing any test code:
1. List the edge cases you plan to cover, one per line, numbered.
2. Wait for me to confirm or change the list.
3. Then write pytest tests for the confirmed cases only.
4. At the end, remind me to verify at least two of the cases by hand and to
   write them in the "Verification" section of the pull request.
```

## Use in the structured code review process

In code review: the "Verification" section of the PR must list at least two cases checked by hand (rule P3).
