# Human-AI collaboration patterns as process contracts

Prototype and study materials for the paper *Human–AI Collaboration Patterns in Software
Processes: Patterns as Contracts, a Phase-Based Selection Guide, and a Study Design for
AI-Assisted Code Review* (Software Process Engineering, Universidad del Cauca, 2026).

**Authors:** María Alejandra Solarte Astaiza, Juan Esteban Mera Mera,
Juliana Andrea Urbano Palomino, Zailyn Estefany Idrobo Rodriguez.

## What is here

| Folder | Content |
| --- | --- |
| `patterns/` | Five human–AI collaboration patterns, each with its contract (precondition → postcondition) and ready-to-paste AI instructions |
| `contract_checker/` | Prototype: a checker that verifies the contracts on a pull request |
| `.github/` | Pull request template and the GitHub Action that runs the checker on every PR |
| `tests/` | Eight example pull requests and the unit tests of the checker |
| `study/` | Pilot protocol, questionnaire, interview guide, metrics, consent form, codebook and data templates |

## The prototype: contract checker

The structured AI-assisted code review process of the paper combines five patterns.
The checker turns their contracts into rules that run on every pull request:

| Rule | Pattern | Clause | What it checks |
| --- | --- | --- | --- |
| P1 | Transparency | precondition | The PR declares whether it contains AI-generated code |
| P2 | Transparency | precondition | If it does, it lists which parts the AI wrote |
| P3 | Delegation with Verification | postcondition | At least two edge cases were verified by hand |
| P4 | Escalation | precondition | The PR declares its risk level (low, medium, high) |
| Q1 | Human-in-the-loop approval | precondition | Someone other than the author approved it |
| Q2 | AI Proposes, Human Discusses | postcondition | The approving review records `Decision: ...` |
| Q3 | Escalation | postcondition | High-risk PRs have a senior approval |

P-rules run when the PR is opened (`--stage pre`); all rules run before merge (`--stage merge`).

### Run it locally

```bash
python -m contract_checker --pr tests/fixtures/compliant/pr.json \
    --reviews tests/fixtures/compliant/reviews.json
pip install pytest && pytest -q      # 10 tests
```

### Use it in your repository

1. Copy `contract_checker/`, `contract_config.json` and `.github/` to your repository.
2. Put your senior reviewers' GitHub logins in `contract_config.json`.
3. Open a pull request: the template asks for the AI involvement, risk and verification,
   and the **Human-AI contract check** job reports which rules pass or fail.
4. Optional: make the job a required status check in the branch protection rules.

## Study data

The classroom pilot was run, but its form responses were lost before analysis, so no
response data are published. See `study/data/README.md`.

## Licence

Code: MIT (see `LICENSE`). Documents and study materials: CC BY 4.0.

---

### Resumen en español

Este repositorio contiene el prototipo y los materiales del proyecto *Colaboración
humano-IA* del curso Ingeniería de Procesos de Software (Universidad del Cauca). Incluye
el catálogo de cinco patrones con sus contratos e instrucciones listas para pegar en la IA,
un verificador de contratos que revisa cada pull request con GitHub Actions, y los
instrumentos del estudio (protocolo del piloto, formulario, guía de entrevista, métricas,
consentimiento y plantillas de datos). Las respuestas del piloto se perdieron, por lo que
solo se publican las plantillas.
