# AGENTS.md

> **Canonical source of project conventions.** This file is the single source of
> truth for how humans and AI agents should work in this repository — every
> agent reads it. Update this file first when conventions change.

## Project Purpose

This repository is a team's entry for the **Mini Hackathon**. The deliverable is
a working prototype that solves the silly problem described in `PURPOSE.md`,
verified against the acceptance criteria in `SPEC.md`, documented in `README.md`,
and presented in ≤5 slides. You have hours, not weeks — scope accordingly.

## Hackathon Workflow

Work the six stages in order. Do not skip ahead to code before the spec exists.

1. **Purpose** — fill in `PURPOSE.md` (under 150 words). Done when your team can
   say who has the problem and why it is worth solving.
2. **Spec** — fill in `SPEC.md`: 3–5 acceptance criteria in Given/When/Then.
   Done when every criterion is testable by an automated test.
3. **Plan** — ask your agent for an implementation plan mapped to the criteria.
   Review it and challenge at least one suggestion before approving.
4. **Build** — one acceptance criterion at a time, test first, commit as you go.
5. **Review** — have the code reviewed, fix important issues, finish `README.md`.
6. **Pitch** — 2-minute pitch + 1-minute Q&A covering Problem, Solution, Demo,
   Impact, Team (see `docs/PRESENTATION.md`).

## Tech Stack

There is no prescribed stack — pick what your team knows and can demo reliably.
Whatever you choose:

- Pin dependencies to exact versions in the project's manifest
  (`requirements.txt`, `package.json`, `pyproject.toml`, …).
- Write automated tests for every acceptance criterion.
- Document install + run + test commands in `README.md`.

## Directory Layout

```
mini-hackathon/
├── AGENTS.md              # Canonical conventions (read by every agent)
├── README.md              # Project README — replace the pack guide before submitting
├── PURPOSE.md             # Deliverable: problem, user, why (<150 words)
├── SPEC.md                # Deliverable: 3–5 Given/When/Then criteria
├── SUBMISSION-CHECKLIST.md
├── templates/
│   └── PROJECT-README.md  # Project README template
├── .agents/skills/        # Agent skills (canonical location)
└── docs/
    ├── WORKFLOW.md        # The six stages in detail
    ├── PROMPTING.md       # How to prompt your agent effectively
    └── PRESENTATION.md    # 5-slide pitch guide
```

Add your application code and tests in whatever layout fits your stack, and
keep this file's tree in sync as the project grows.

## Coding Style

- Follow the conventions of the language and framework you chose.
- **Separate I/O from logic.** Keep request handling, rendering, and other side
  effects at the edges; put decisions in pure functions that take values and
  return values — no framework imports or file/network access inside them.
  This is what makes criteria testable.
- Type hints / static types where the language supports them; docstrings on
  modules and public functions.
- Keep functions small and single-purpose; no hidden global state.
- Put tunables (thresholds, limits, windows) in one config location, not
  inline magic numbers.

## Dependency Management

- All dependencies live in the project's manifest, **pinned to exact
  versions**. When you add one: pin it, verify it installs, and note why.
- Develop inside a virtual environment or equivalent isolated environment.
- Do **not** commit `.env` files, API keys, tokens, or personal data — ever.
  Use environment variables and document required vars in `README.md`.

## Testing

- **Every acceptance criterion in `SPEC.md` must map to at least one passing
  automated test.** Update the verification table in `SPEC.md` as you go —
  judges check it.
- Test pure logic directly; use the framework's test client / harness for the
  I/O layer. Never depend on a real server, browser, or external API in unit
  tests — mock those boundaries.
- Keep the suite green before every commit.

## Running the App

Document the exact commands in `README.md` — judges and teammates will follow
them verbatim. Whatever you bind, prefer `127.0.0.1` over `0.0.0.0` unless you
have a reason and a plan for auth.

## Handling Secrets & Large Files

- Secrets go in `.env` (git-ignored). Provide `.env.example` with placeholder
  names if your app needs config.
- Model weights, datasets, generated media, and anything large go in
  git-ignored paths (`models/`, `data/`, `outputs/`). Reference them by
  configurable path, never commit them.

## Working Agreements for Agents

- Read `PURPOSE.md` and `SPEC.md` before writing code. If they are empty or
  contradictory, stop and help the team fill them in first.
- Implement **one acceptance criterion at a time**: write its failing test,
  implement, watch it pass, commit. Do not build ahead of the spec.
- Challenge, don't obey: when asked for a plan, propose the simplest thing that
  satisfies the criteria and flag scope you think is too big for the timebox.
- Review generated code before it is committed — you are responsible for
  explaining every line the team ships.
- Record uncertainty under **Open Questions** in `SPEC.md` instead of inventing
  requirements.
- Keep `README.md`, `SPEC.md`, and this file consistent when conventions change.
- Disclose AI-tool usage in `README.md` → AI Usage Disclosure before submitting.

## Agent Skills

If your agent supports the Agent Skills format, `hackathon-builder` is
available at `.agents/skills/hackathon-builder/SKILL.md`. It walks a team from
spec to tested prototype one criterion at a time.
