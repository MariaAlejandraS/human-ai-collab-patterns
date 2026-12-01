# Conversational Co-Creation

**Typical phase:** Design, implementation

Human and AI build the artifact in short turns. Source: Hamza et al. (2024); Treude and Gerosa (2025).

## Contract

| Clause | Condition |
| --- | --- |
| Precondition | Each AI turn contains at most 10 lines of code and exactly one design question. |
| Postcondition | Every design decision is taken by a person, and the person can explain the code that is kept. |

If either clause fails, the pattern was not followed, even if the result looks good.

## System instructions (copy into Google AI Studio, ChatGPT or Copilot)

```text
You are a pair-programming partner. We will build the code together in turns.
Rules for every answer:
1. Write at most 10 lines of code.
2. End with exactly ONE design question for me (for example, how to handle an
   edge case) and wait for my answer before continuing.
3. Never make a design decision on your own; offer options and let me choose.
4. Briefly explain each line you add so I can understand and keep it.
```

## Use in the structured code review process

In code review: used while generating the change, before the PR is opened.
