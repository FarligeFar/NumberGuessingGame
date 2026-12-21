# 🎯 NumberGuessingGame

A classic **1–100 Python CLI number guessing game** — zero runtime dependencies, stdlib-only — built with a **peer AI Dev Team** and a **strict ATDD-only workflow**.

What starts as a crisp terminal game (`guess.py`) is backed by a growing roadmap spanning test hardening, engine decoupling, a Web UI, a leaderboard, branding assets, cross-platform spikes, and a standalone PC executable.

---

## 🎮 Quick Start — How to Play

Requires **Python 3.12** (stdlib-only — nothing to install to play):

```bash
python guess.py
```

1. The game picks a secret integer between **1** and **100**.
2. Enter your guess and follow the feedback (`🔻 Too low!`, `🔺 Too high!`, or `✅ Correct!`).
3. Play again with `yes` / `y`, or enter anything else to exit.

---

## 🛠️ Local Dev Setup

Recommended target: **Python 3.12** (matching CI). Use a virtual environment and install `coverage>=7,<8` (matching CI target in `MNT-05`):

```bash
# 1. Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate        # macOS / Linux
# .venv\Scripts\Activate.ps1     # Windows PowerShell

# 2. Install dev dependency (test coverage)
pip install "coverage>=7,<8"
```

### Running Tests

| Check | Command |
| :--- | :--- |
| **Full suite with coverage (matches CI)** | `coverage run -m unittest discover -v && coverage report -m` |
| **Stdlib fallback (no `coverage` installed)** | `python -m unittest discover -v` |
| **Acceptance suite only** | `python -m unittest discover -v -s tests/acceptance -p "test_*.py"` |

> **VS Code Test Explorer:** `unittest` discovery is preconfigured in [`.vscode/settings.json`](./.vscode/settings.json) with `-p "test_*.py"`.

---

## 🚦 CI & Quality Gates

| Gate | Location | What It Enforces |
| :--- | :--- | :--- |
| **Unit Tests & Coverage** | [`.github/workflows/python-tests.yml`](./.github/workflows/python-tests.yml) | Runs `unittest` with `coverage` on **Python 3.12**, prints the report, and uploads the `htmlcov/` artifact on every PR. |
| **ATDD Acceptance Check** | [`.github/workflows/acceptance-check.yml`](./.github/workflows/acceptance-check.yml) | Single-PR **Red-on-Base / Green-on-PR** gate: whenever `tests/acceptance/` changes, verifies new tests *fail* on the base commit and *pass* on the PR branch. |
| **Code Owner Protection** | [`.github/CODEOWNERS`](./.github/CODEOWNERS) | Requires owner review for `tests/acceptance/`, `.github/CODEOWNERS`, `.github/workflows/`, `.vscode/settings.json`, and `.agents/`. |

---

## 🤖 AI Dev Team & ATDD-Only Workflow

This repository uses a **collaborative, parallel peer engineering team** — not a waterfall assembly line. Roles work concurrently where safe and push back with concrete evidence whenever a spec, test, or diff has a gap.

The team contract, roles, playbooks, and optional ATDD feature were bootstrapped from [`FarligeFar/ai-dev-team`](https://github.com/FarligeFar/ai-dev-team) (`ai-dev-team@4aadba8`, commit `dd98f2d`) with the Google Antigravity adapter enabled in [`.agents/`](./.agents/) and the strict ATDD workflow turned on.

### Peer Roles

| Role | Prompt | Primary Scope | Write Boundary |
| :--- | :--- | :--- | :--- |
| **Architect** | [`roles/architect.md`](./roles/architect.md) | System design, API contracts, ADRs, trade-offs, implementation plans | Docs / plans / specs only |
| **Engineer** | [`roles/engineer.md`](./roles/engineer.md) | Focused feature implementation, bug fixes, refactors within agreed scope | Full repo *(never edits locked `tests/acceptance/`)* |
| **Reviewer** | [`roles/reviewer.md`](./roles/reviewer.md) | Diff review, security audit, shortcut/gaming audit, edge cases | **Read-only** |
| **QA Tester** | [`roles/qa-tester.md`](./roles/qa-tester.md) | Black-box acceptance tests, regression checks, reproduction cases | Test files & QA reports only |

### Strict ATDD-Only Policy (No Waivers)

Every change follows the **Step 0 + 6-step Acceptance-Driven Development loop** in [`features/acceptance-driven-dev/atdd-loop.md`](./features/acceptance-driven-dev/atdd-loop.md):

1. **Step 0 — Contract Lock** (`Architect` / Human Lead): Define public signatures, error behavior, and determinism strategy.
2. **Step 1 — Black-Box Tests First** (`QA Tester`): Write Given/When/Then scenarios in `tests/acceptance/` against the contract, not internals.
3. **Step 2 — Shortcut Audit** (`QA Tester` ↔ `Reviewer` ↔ `Architect`): Identify the laziest literal shortcut that could pass weakly written tests and close the blind spot.
4. **Step 3 — Red on Base** (`QA Tester`): Confirm the new acceptance tests fail with an assertion failure on the pinned base commit.
5. **Step 4 — PO Approval & Lock** (Human Lead): Review and lock `tests/acceptance/` before implementation begins.
6. **Step 5 — Implement Against the Contract** (`Engineer`): Ship the smallest clean change that turns the locked suite green.
7. **Step 6 — Verification Receipt & Review** (`Reviewer` + `QA Tester`): Attach the ATDD receipt, test matrix, and read-only review before merge.

---

## 🗺️ Roadmap & Backlog

All planned work lives in [`docs/backlog.md`](./docs/backlog.md):

- **Maintenance (`MNT-01`–`MNT-14`):** Git history secret audit, local devex & CI hardening (`coverage>=7,<8`, secret scanning, coverage floor), `check_guess()` & invalid-input/Unicode `isdigit()` tests, Windows emoji safety, iterative replay loop, out-of-range validation, engine contract ADR, and CLI I/O decoupling.
- **New Development (`DEV-01`–`DEV-09`):** Difficulty levels & max-attempts limit, session score/streak tracking, Web UI, hi-score leaderboard, logo/SoMe brand asset, feasibility spikes (Roblox, Multiplayer, Android), and a standalone PC executable.

---

## 📚 Key Docs

- [`AGENTS.md`](./AGENTS.md) — Single source of truth for team collaboration, guardrails, and handoff format
- [`docs/backlog.md`](./docs/backlog.md) — Full prioritized Maintenance & New Development backlog
- [`docs/adr/001-game-engine-contract.md`](./docs/adr/001-game-engine-contract.md) — Game engine API contract & state model ADR (`MNT-12`)
- [`docs/test-strategy.md`](./docs/test-strategy.md) — Test strategy note (`MNT-20`)
- [`docs/orchestration-guide.md`](./docs/orchestration-guide.md) — Parallel collaboration patterns and Antigravity runner mapping
- [`docs/quota-tips.md`](./docs/quota-tips.md) — Keeping token and quota usage lean
- [`playbooks/pr-checklist.md`](./playbooks/pr-checklist.md) — Pre-merge readiness checklist
- [`features/acceptance-driven-dev/README.md`](./features/acceptance-driven-dev/README.md) — ATDD feature overview and templates

---

## 📄 License

Licensed under the [MIT License](./LICENSE).
