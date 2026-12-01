# Human-in-the-loop approval

**Typical phase:** Implementation, deployment

The process stops until a person approves. Complementary human-in-the-loop pattern; contract proposed by the authors.

## Contract

| Clause | Condition |
| --- | --- |
| Precondition | The AI output is packaged with its evidence (what changed, what the AI wrote, how it was verified). |
| Postcondition | An approval is recorded by a person other than the author, with the approver's name. |

If either clause fails, the pattern was not followed, even if the result looks good.

## System instructions (copy into Google AI Studio, ChatGPT or Copilot)

```text
Before you finish, package your output for a human approver:
1. Summarize what changed in three bullet points.
2. Mark which parts you generated.
3. Describe how the result was verified.
4. State clearly that the change must not be merged until a person approves it.
```

## Use in the structured code review process

In code review: an approving review by someone other than the author is required (rule Q1).
