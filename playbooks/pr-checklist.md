# Playbook: PR Readiness Checklist

A lightweight, reusable checklist to verify a pull request before merge.

**Can run in parallel:** `Reviewer` audit and `QA Tester` verification can run at the same time once the `Engineer` posts a working diff.

**Separation rule:** The author (`Engineer`) completes Section 1 only and must **not** self-certify Sections 2 or 3.

**Low-risk solo fast path:** For docs-only or tiny low-risk solo changes (**excluding** auth, secrets, public APIs, DB schemas, and CI/config changes), complete Section 1, record checks run, and mark Sections 2–3 `N/A — low-risk solo change`.

---

## 1. Scope & Hygiene (`Engineer`)

- [ ] Diff stays strictly within the requested scope (no drive-by refactors, dead code, or unintended lockfile/generated-file diffs).
- [ ] New dependencies, if any, are justified and noted.
- [ ] No secrets, API keys, `.env` files, or debug artifacts are committed.
- [ ] Public API or breaking changes are explicitly documented in the PR description.
- [ ] All configured test, lint/typecheck, **and** build commands from [`AGENTS.md`](../AGENTS.md) pass cleanly (attach exact command, exit code, and concise summary output).

## 2. Code, Security & Shortcut Audit (`Reviewer` — Read-Only)

- [ ] Inspected full branch diff (`git diff <base>...HEAD`, e.g., `origin/main...HEAD`, plus `git status`)—or inspected parent-supplied output when the read-only runner omits shell access.
- [ ] Logic matches the goal and acceptance criteria.
- [ ] Edge cases are handled (empty inputs, nulls, boundaries, timeouts, partial failures).
- [ ] No security regressions (injection, auth/authz bypass, unsafe I/O, secret leakage).
- [ ] No shortcut/gaming patterns (hardcoded fixture returns, swallowed errors, `@skip`/`xfail` workarounds, mocking the unit under test, narrowed assertions, test-only branches in production code, or stale/filtered verification output).
- [ ] Matches sibling/template parity and repo conventions (per [`roles/reviewer.md`](../roles/reviewer.md) and [`AGENTS.md`](../AGENTS.md)).
- [ ] Error handling is explicit and does not swallow actionable failures.
- [ ] No **Blocker** findings remain open, and any deferred **Important** findings are tracked or waived in Section 4.

## 3. Verification & Regression (`QA Tester`)

- [ ] Automated tests cover the happy path and key failure/boundary cases (bug/regression tests failed before the fix with an **assertion failure**, not an import/collection error).
- [ ] **Full** configured test command from [`AGENTS.md`](../AGENTS.md) passes (exact command, exit code, and executed vs. skipped vs. parametrized/`subTest` counts attached—no zero-tests-collected pass or cherry-picked subset).
- [ ] No uninvestigated flaky retries; tests checked for CI/local parity (seed, env, ordering).
- [ ] User-facing changes were verified in the UI/browser (attach route/result, or mark `N/A (no user-facing change)` vs. `UNVERIFIED (env unavailable — needs waiver)`).
- [ ] High-risk items flagged by `Reviewer` have corresponding test coverage or documented manual verification.

## 4. Merge Sign-Off (Human Lead)

- [ ] Open questions, trade-offs, and deferred **Important** findings are resolved or tracked as issues/waivers.
- [ ] Risks accepted for follow-up are tracked as issues/notes.
- [ ] *(Optional features)* If enabled in [`AGENTS.md`](../AGENTS.md), verify their gates:
  - **ATDD** ([`atdd-loop.md`](../features/acceptance-driven-dev/atdd-loop.md)): `ATDD Receipt` attached and `tests/acceptance/` untouched (or Human Lead–approved change).
  - **Self-Optimization** (`features/self-optimization/crystallization-loop.md`): shadow-verification passed, fallback-on-drift tested, and promotion bar met with Human Lead sign-off.
- [ ] Ready to merge.

---

## Verdict
`READY` | `NOT READY`
*(Mapping: QA `FAIL` or any unchecked item in Sections 1–3 without an explicit Human Lead waiver forces `NOT READY`; QA `PASS WITH RISKS` requires tracked waiver/risk in Section 4 for `READY`; QA `PASS` + clean Sections 1–2 allows `READY`.)*
