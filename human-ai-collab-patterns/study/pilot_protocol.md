# Classroom pilot protocol

**Goal:** check that the experimental protocol is feasible and that the patterns can be
written as reusable instructions. It is not designed to measure effects.

**Setting:** live workshop in the Software Process Engineering course, Universidad del
Cauca, 2026. Duration: about 18 minutes. Tool: Google AI Studio (free, browser only).

**Participants:** students working in pairs.

**Case:** "Students want to see their grades on their phone."

## Procedure

Each round has two attempts:

- **Attempt 1 (as usual):** the pair asks the AI directly, with no instructions.
- **Attempt 2 (with the pattern):** the pair pastes the pattern into the
  *System instructions* panel and repeats the task.

| Round | Phase | Time | Task | Pattern in attempt 2 |
| --- | --- | --- | --- | --- |
| 1 | Requirements | 5 min | Write the user story for the case | [AI Proposes, Human Discusses](../patterns/01-ai-proposes-human-discusses.md) |
| 2 | Implementation | 5 min | Python function that computes a grade average | [Conversational Co-Creation](../patterns/02-conversational-co-creation.md) |
| 3 | Testing | 4 min | pytest tests for that function | [Delegation with Verification](../patterns/03-delegation-with-verification.md) |

After the three rounds, each participant answers the form in `questionnaire.md`.

## Known threat

The second attempt benefits from already knowing the task (order and learning effect).
The controlled experiment planned in the paper therefore assigns each condition to a
different group.
