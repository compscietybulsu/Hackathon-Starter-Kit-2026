# Mini Hackathon Starter Pack

Everything a team needs to go from zero to submitted: planning templates,
agent conventions, a guided-builder skill, and workflow docs. Fork it (or copy
it), pick your stack, and start at [`PURPOSE.md`](PURPOSE.md).

> **Teams:** this README is the *pack guide*. Before you submit, replace it
> with your project's README using
> [`templates/PROJECT-README.md`](templates/PROJECT-README.md) — judges read the
> root `README.md` as your project documentation.

## What's inside

| Path | Purpose |
|---|---|
| [`PURPOSE.md`](PURPOSE.md) | **Deliverable.** The silly problem, intended user, why — under 150 words. |
| [`SPEC.md`](SPEC.md) | **Deliverable.** 3–5 testable acceptance criteria (Given/When/Then) + out-of-scope. |
| [`SUBMISSION-CHECKLIST.md`](SUBMISSION-CHECKLIST.md) | Everything required before the deadline. |
| [`templates/PROJECT-README.md`](templates/PROJECT-README.md) | Project README template — copy over `README.md` at submission. |
| [`AGENTS.md`](AGENTS.md) | Canonical conventions for whatever AI agent your team uses. |
| [`.agents/skills/`](.agents/skills/) | `hackathon-builder` skill — agent-agnostic canonical location. |
| [`docs/WORKFLOW.md`](docs/WORKFLOW.md) | The six hackathon stages in detail. |
| [`docs/PROMPTING.md`](docs/PROMPTING.md) | How to prompt your agent so it builds what you specified. |
| [`docs/PRESENTATION.md`](docs/PRESENTATION.md) | The 5-slide pitch plan and demo tips. |

## Prerequisites

| Requirement | Description |
|---|---|
| **GitHub Account** | Required for your team's project repository. |
| **Git** | Version control and collaboration. |
| **A runtime** | Whatever your stack needs (Python, Node, etc.). |
| **AI Coding Agent** | Kiro, Claude, Codex, Cursor, Copilot, Devin, or similar — all read `AGENTS.md`. |
| **Device** | A laptop capable of running your dev tools during the hackathon. |

## Quickstart

1. Fork or copy this repo, then fill in `PURPOSE.md` and `SPEC.md`.
2. Tell your agent: *"Read AGENTS.md and PURPOSE.md/SPEC.md, then propose an
   implementation plan mapped to the acceptance criteria."*
3. Build one criterion at a time — failing test first, commit per criterion.
   If your agent supports skills, invoke `hackathon-builder` to run this loop
   for you.

## The workflow in one breath

**Purpose → Spec → Plan → Build → Review → Pitch.** Fill `PURPOSE.md` and
`SPEC.md` first, get your agent to plan against the spec, build one acceptance
criterion at a time with tests, then pitch in five slides. Details:
[`docs/WORKFLOW.md`](docs/WORKFLOW.md).

## Ground rules that keep you out of trouble

- **At least two automated tests must pass** — map every acceptance criterion
  to a test in `SPEC.md`.
- **No secrets in the repo.** `.env`, keys, and tokens are git-ignored — keep
  them that way.
- **Disclose AI usage** in the project README before submitting.
- **Commit early and often**, and push before the deadline — the repository
  must be accessible to judges.

## Judging at a glance (100 pts)

| Criteria | Points |
|---|---:|
| Understanding of the Problem | 20 |
| Impact and Usefulness | 20 |
| Technical Execution | 20 |
| Usability | 15 |
| Privacy and Responsibility | 15 |
| Originality and Presentation | 10 |

Full criteria and the submission form details are in the official kit README
and [`SUBMISSION-CHECKLIST.md`](SUBMISSION-CHECKLIST.md).

---

**Built and maintained by the Computer Science Society.**

*Code, Create, and Connect.*
