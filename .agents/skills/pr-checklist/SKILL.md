---
name: pr-checklist
description: >-
  Runs the repository's pre-merge PR readiness checklist across scope hygiene,
  read-only code/security review, and QA verification. Use when the user asks
  to review a branch, audit a PR, or verify merge readiness.
---

# PR Checklist Skill

Execute the reusable workflow defined in `playbooks/pr-checklist.md` using the shared contract in `AGENTS.md`.

## Steps

1. Read `AGENTS.md` and `playbooks/pr-checklist.md` (inspect `git diff <base>...HEAD`, e.g., `origin/main...HEAD`, plus `git status`).
2. Enforce separation: the author (`Engineer`) completes Section 1 only and must **not** self-certify Sections 2–3—except docs-only or tiny low-risk solo changes (excluding auth, secrets, public APIs, DB schemas, CI/config), which complete Section 1, record checks run, and mark Sections 2–3 `N/A — low-risk solo change`.
3. Otherwise run **Reviewer** (`roles/reviewer.md`, read-only with parent-supplied `git diff <base>...HEAD` and `git status`) and **QA Tester** (`roles/qa-tester.md`, with write/exec tools via `define_subagent` `EnableWriteTools: true` or the main session) in parallel; run all configured test, lint/typecheck, and build commands from `AGENTS.md` with exact commands, exit codes, and results. If checks cannot be executed, keep them `UNVERIFIED` / `NOT READY` without an explicit Human Lead waiver.
4. Check Section 4 optional-feature gates if enabled in `AGENTS.md` (ATDD receipt & `tests/acceptance/` untouched; Self-Optimization shadow-verify, fallback test, and sign-off).
5. Return a concise summary with verdict (`READY` / `NOT READY`), remaining **Blocker** / **Important** items, and checklist status. Any QA `FAIL` or unchecked item in Sections 1–3 without an explicit Human Lead waiver forces `NOT READY`; QA `PASS WITH RISKS` requires a tracked waiver/risk in Section 4 for `READY`.
