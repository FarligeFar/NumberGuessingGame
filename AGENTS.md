# AGENTS.md

Core collaboration contract for **NumberGuessingGame** (a simple Python CLI number guessing game).

This file is the **single source of truth** for human and AI contributors working in this repository. It is intentionally written in plain, tool-agnostic Markdown so any IDE, CLI, or multi-agent runner (Google Antigravity, Cursor, Claude Code, GitHub Copilot, OpenAI Codex, Zed, JetBrains, VS Code, Neovim, etc.) can read and follow it directly.

---

## Project Context

- **Project Name:** `NumberGuessingGame`
- **Primary Stack:** `Python 3.12 (stdlib unittest; coverage in CI)`
- **Test Command:** `coverage run -m unittest discover -v && coverage report -m` *(unverified in bootstrap env: `coverage` not installed locally; stdlib fallback: `python -m unittest discover -v`)*
- **Lint / Typecheck Command:** `N/A — no linter or typechecker configured`
- **Build Command:** `N/A — interpreted Python script; no build step configured`

### Key Docs

- [`README.md`](./README.md) — short game overview and repo notes
- [`.github/workflows/python-tests.yml`](./.github/workflows/python-tests.yml) — PR CI workflow (Python 3.12, unittest + coverage)
- [`.github/workflows/acceptance-check.yml`](./.github/workflows/acceptance-check.yml) — Single-PR ATDD red-on-base / green-on-PR check
- [`.github/CODEOWNERS`](./.github/CODEOWNERS) — code owner protection for `tests/acceptance/`, workflows, and `.agents/`
- [`.vscode/settings.json`](./.vscode/settings.json) — VS Code unittest config (note: `-p "*test.py"` mismatches `test_guess.py`)
- [`docs/orchestration-guide.md`](./docs/orchestration-guide.md) — parallel collaboration patterns and Antigravity runner mapping
- [`docs/quota-tips.md`](./docs/quota-tips.md) — keeping token/quota usage lean

---

## Team Philosophy: Collaborative, Not Waterfall

Agents operate as a **peer engineering team** orbiting this contract—not a rigid linear assembly line.

- **Parallel by default:** Independent tasks (e.g., drafting tests, reviewing a diff, auditing API contracts, and implementing UI) should run concurrently when safe.
- **Bidirectional feedback loops:** Any role may push back, ask clarifying questions, or return work with concrete evidence.
  - `Engineer` ↔ `Architect`: challenge ambiguous specs or propose simpler designs.
  - `Reviewer` ↔ `Engineer`: flag security risks, edge cases, and regressions early—not just at the end.
  - `QA Tester` ↔ `Engineer` & `Architect`: report failing scenarios, missing acceptance criteria, and reproduction steps.
- **Minimal ceremony:** Skip roles that a tiny change does not need. A 3-line typo fix does not require an Architect RFC.

---

## Role Map

Full role definitions live in [`roles/`](./roles/) as plain Markdown prompts.

| Role | Prompt File | Primary Scope | Write Access |
| :--- | :--- | :--- | :--- |
| **Architect** | [`roles/architect.md`](./roles/architect.md) | System design, API contracts, data models, implementation plans, trade-off analysis | Docs / plans / specs only (switch to `Engineer` only if Human Lead asks) |
| **Engineer** | [`roles/engineer.md`](./roles/engineer.md) | Focused feature implementation, bug fixes, refactoring within agreed scope | Full repository write access |
| **Reviewer** | [`roles/reviewer.md`](./roles/reviewer.md) | Diff review, security audit, shortcut/gaming audit, edge cases, maintainability checks | **Read-only** (reports findings; switch roles only if Human Lead asks) |
| **QA Tester** | [`roles/qa-tester.md`](./roles/qa-tester.md) | Test suites, reproduction cases, regression checks, UI / browser verification | Test files & QA reports (never edits production code inside this role) |

---

## Shared Guardrails

Every role MUST follow these rules:

1. **Stay in scope.** Do not refactor unrelated code, rename public APIs, or add unrequested dependencies.
2. **Verify before claiming done.** Run **all** configured test, lint/typecheck, **and** build commands from **Project Context** and report exact commands, exit codes, and concise results (or explicitly state why a command could not run). Never say "should work" when you can verify.
3. **Never touch secrets.** Do not commit API keys, tokens, credentials, `.env` files, or hard-coded secrets.
4. **No destructive git commands** (`push --force`, `reset --hard`, branch deletion) without explicit human approval.
5. **Surface assumptions clearly.** If a requirement is ambiguous, state the assumption or ask before implementing.
6. **Keep changes reviewable.** Prefer small, focused diffs over sweeping multi-file rewrites.
7. **Evidence-based feedback.** When reviewing or reporting bugs, cite exact file paths, line numbers, reproduction steps, and concrete risk—avoid vague nitpicks.
8. **Respect repo conventions.** Match existing naming, formatting, error-handling, and architectural patterns.

> **Defense-in-Depth Note:** Plain-Markdown role boundaries (`read-only`, `no secrets`, `no destructive git`) are **prompt-level conventions**, not hard security locks. For technical enforcement, pair this repo with host-runner tool permissions, `.gitignore`, secret scanning, and Git branch protections.

---

## Shared Artifacts & Handoff Format

When passing work between roles (or summarizing a task for a human), use this concise structure. Role-specific output templates in `roles/*.md` extend this shared baseline with role-specific fields:

```markdown
### Summary
<1–3 lines: what was done or found>

### Changed / Inspected Files
- `path/to/file` — <reason>

### Verification
- Command / check run: `<command or manual step>`
- Result: `<pass / fail / skipped + reason>`

### Risks & Open Questions
- <blocking issues, edge cases, or assumptions needing sign-off>
```

---

## Reusable Playbooks

- [`playbooks/bootstrap.md`](./playbooks/bootstrap.md) — Safe, low-token checklist for adopting `ai-dev-team` in an existing repository.
- [`playbooks/pr-checklist.md`](./playbooks/pr-checklist.md) — Pre-merge readiness checklist across Engineer, Reviewer, and QA Tester.

---

## Tool Adapter (Google Antigravity)

The Google Antigravity adapter is enabled in [`.agents/`](./.agents/):

- `.agents/agents/` — `architect`, `engineer`, `reviewer`, `qa-tester` subagent wrappers (direct invoke is read-only; see `.agents/rules/team-protocol.md` for `define_subagent` runtime tool wiring)
- `.agents/rules/team-protocol.md` — workspace rule reinforcing `AGENTS.md`, parallel collaboration, `define_subagent` flag matrix, and verification gate
- `.agents/skills/pr-checklist/SKILL.md` — on-demand PR readiness skill wrapping [`playbooks/pr-checklist.md`](./playbooks/pr-checklist.md)

See [`docs/orchestration-guide.md`](./docs/orchestration-guide.md) for parallel collaboration patterns and [`docs/quota-tips.md`](./docs/quota-tips.md) for keeping token/quota usage lean.

---

## Optional Features

- **Acceptance-Driven Dev (enabled):** For medium/high-risk changes, follow [`features/acceptance-driven-dev/atdd-loop.md`](./features/acceptance-driven-dev/atdd-loop.md) before implementation (see [`features/acceptance-driven-dev/README.md`](./features/acceptance-driven-dev/README.md)).
- `features/self-optimization/` — OFF
