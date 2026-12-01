# AI Proposes, Human Discusses

**Typical phase:** Requirements, design

The AI proposes options; the team discusses and decides. Source: Hamza et al. (2024); Treude and Gerosa (2025).

## Contract

| Clause | Condition |
| --- | --- |
| Precondition | The AI delivers exactly two alternatives, each with its explicit assumptions. |
| Postcondition | A team decision is recorded: which option was chosen, with what changes, and why. |

If either clause fails, the pattern was not followed, even if the result looks good.

## System instructions (copy into Google AI Studio, ChatGPT or Copilot)

```text
You are a requirements assistant working with a software team.
When the team describes a need:
1. Propose exactly TWO alternative user stories in the format
   "As a <role>, I want <goal>, so that <benefit>".
2. Under each one, list its assumptions explicitly.
3. Do NOT choose between them. End by asking the team which option it prefers
   and what it would change.
4. When the team decides, restate the decision in one line that starts with
   "Decision:" so it can be recorded.
```

## Use in the structured code review process

In code review: the AI pre-reviews the PR and proposes comments; the reviewer discusses them and records "Decision:" in the approving review (rule Q2).
