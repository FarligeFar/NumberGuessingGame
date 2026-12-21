# Release 3 Retrospective Notes — "Core Gameplay, Test Strategy & Readiness Gates"

- **Release:** Release 3 (*"Core Gameplay, Test Strategy & Readiness Gates"*) — **`v1.2.0`**
- **Date:** `2026-12-21`
- **Baseline:** `4f31ca5` (`main`, post-PR #23)
- **PRs covered:** PR #19 → PR #23
- **Items delivered:** `8/8` (`MNT-16`, `MNT-20`, `MNT-22`, `MNT-25`, `MNT-29`, `MNT-34`, `MNT-35`, `DEV-01`)
- **Format:** Starfish Retrospective (`Keep Doing` · `More Of` · `Less Of` · `Stop Doing` · `Start Doing`)
- **Placement:** Mirrors `docs/retrospectives/R1-retrospective-notes.md`, `docs/retrospectives/R2-retrospective-notes.md`, `docs/adr/`, and `docs/release-notes/`

---

## Consolidated Starfish Summary

Cross-team synthesis of the sharpest Release 3 learnings:

### Keep Doing
- **Contract-first sequencing & single-writer discipline:** Landing contract fixes before features (`MNT-35` + `MNT-34` → `DEV-01`) and preserving single-writer ownership on `guess.py`, `README.md`, and `docs/backlog.md` delivered zero merge friction.
- **Sharp Step 2 shortcut audits & supply-chain rigor:** Early audits caught real contract/logic gaps (`medium`/`hard` preset caps, non-`int`/`bool`/negative `GameConfig`, `play_game()` loss reveal), while `actionlint.yml` upheld full supply-chain rigor (pinned `actions/checkout` SHA + `ACTIONLINT_SHA256` + `contents: read`).
- **Fresh read-only ATDD Step 6 receipts:** Running independent verification with exact commands, exit codes, link checks, and package-less `tests/acceptance/` checks kept verification honest and reproducible.
- **PO approval gates on locks & releases:** Enforcing explicit PO sign-off on Step 4 acceptance-test locks and formal GitHub Releases (`v1.2.0`).

### More Of
- **Wave 0 scoping hygiene & pre-flight code inspection:** Strictly filtering `Needs PO Shaping` flags and PO-gated dependencies upfront, and inspecting code before sizing (`MNT-34` turned out to be a 2-line fix; `DEV-01` reused `MNT-13`'s `GameConfig`/`max_attempts`).
- **Step 2 audits catching real runtime gaps:** Continuing targeted edge-case checks like `DEV-01` (`GameConfig` negative/bool validation, `play_game()` loss reveal).
- **Verbatim doc verification against source of truth:** Checking release notes and summary docs (`r3-final.md`) verbatim against `docs/backlog.md` and `r2-final.md` before merge.

### Less Of
- **Volatile `file:line` references inside living docs:** Reducing stale line-number references in backlog cards, `docs/architecture.md`, and `ADR-001` during waves where code shifts underneath them.
- **Assuming `tests/acceptance/` covers the CI coverage floor:** `python-tests.yml` measures root unit tests—PR #21's first push (`7ae9663`) dropped to `82%` before `c70bf98` raised it to `99%`.
- **Shipping PRs without local coverage verification:** Catching coverage drops only in CI instead of locally before opening/updating the PR.

### Stop Doing
- **Overloading `tests/acceptance/` with exhaustive matrices & mislabeling them:** Stopping the packing of exhaustive edge-case matrices into `tests/acceptance/` when fast helper/branch unit tests belong in root `test_guess.py`, and stopping framing `tests/acceptance/` counts as "E2E" without distinguishing fast in-process checks vs. real subprocess/browser tests.
- **Bypassing Reviewer or solo-running team-assigned checks:** Never bypassing Reviewer on closeout PRs and release notes (PR #22 shipped `r3-final.md` pointing at `7de5eff` while targeting `6e0fbea` until PO caught it), and stopping Coordinator solo execution of reviews, release-note checks, or backlog re-audits instead of delegating to the real subagents.
- **Working without local `coverage` installed:** Stopping reliance on CI-only coverage checks when `MNT-02` documented local `coverage` setup but the environment still lacked it.

### Start Doing
- **Test Pyramid Guardrail, scoped AT runs & feature traceability:** Applying the Test Pyramid Guardrail, scoping AT execution (`MNT-36`), and linking shipped capabilities to their locked test classes in `docs/features.md` (`MNT-37`).
- **Mandatory release-tag Reviewer gate & pre-UI safety lock:** Requiring a Reviewer accuracy audit on every release-tag/closeout PR, and locking `DEV-04` safety/moderation rules before UI code starts.
- **Local CI parity & fresh wave contexts:** Running full CI test + coverage checks locally before pushing PRs that touch `guess.py`, and scoping fresh wave-specific agent contexts.
- **Cross-client parity & R4 split watch:** Checking cross-client parity early before R4 splits into static JS (`DEV-03` Option A) and Python backend (`DEV-10` Option B).

---

## Role-by-Role Starfish Notes

### Architect
- **Keep Doing:** Contract fixes before features (`MNT-35` + `MNT-34` → `DEV-01`) and early Step 2 shortcut audits.
- **More Of:** Strictly filtering `Needs PO Shaping` flags and PO-gated dependencies at Wave 0 scoping.
- **Less Of:** Stale `file:line` refs inside backlog cards & ADRs after refactors.
- **Stop Doing:** Framing `tests/acceptance/` counts as "E2E" without distinguishing fast in-process checks vs. real subprocess/browser tests.
- **Start Doing:** Checking cross-client parity early before R4 splits into static JS (`DEV-03` Option A) and Python backend (`DEV-10` Option B).

### QA Tester
- **Keep Doing:** Fresh read-only ATDD Step 6 verification with exact commands, exit codes, link checks, and package-less `tests/acceptance/` checks.
- **More Of:** Step 2 audits like `DEV-01` catching real gaps (`GameConfig` negative/bool, `play_game()` loss reveal).
- **Less Of:** Assuming `tests/acceptance/` counts toward `python-tests.yml` coverage floor (PR #21 first push `7ae9663` dropped to `82%`; `c70bf98` raised to `99%`).
- **Stop Doing:** Packing exhaustive edge-case matrices into `tests/acceptance/` when fast helper/branch unit tests belong in root `test_guess.py`.
- **Start Doing:** Applying Test Pyramid Guardrail, scoping AT runs (`MNT-36`), and linking shipped capabilities to test classes in `docs/features.md` (`MNT-37`).

### Reviewer
- **Keep Doing:** Supply-chain rigor (`actionlint.yml` pinned `actions/checkout` SHA + `ACTIONLINT_SHA256` + `contents: read`) and sharp Step 2 audits (`medium`/`hard` preset caps, non-`int` `GameConfig`).
- **More Of:** Verifying docs verbatim against source-of-truth files (`r3-final.md` vs. `docs/backlog.md` & `r2-final.md`) before merge.
- **Less Of:** Coupling docs to volatile line numbers (`docs/architecture.md`, `ADR-001`) in the same wave as code shifting them.
- **Stop Doing:** Bypassing Reviewer on closeout PRs and release notes (PR #22 shipped `r3-final.md` pointing at `7de5eff` while targeting `6e0fbea` until PO caught it).
- **Start Doing:** Requiring a Reviewer accuracy audit on every release-tag PR, and locking `DEV-04` safety/moderation rules before UI code.

### Engineer
- **Keep Doing:** Single-writer discipline on `guess.py`, `README.md`, and `docs/backlog.md` (zero merge friction).
- **More Of:** Pre-flight code inspection before sizing (`MNT-34` 2-line fix; `DEV-01` reused `MNT-13`'s `GameConfig`/`max_attempts`).
- **Less Of:** Shipping PRs without local coverage checks (PR #21 drop caught only by CI).
- **Stop Doing:** Working without a local `coverage` install (`MNT-02` documented it, env still lacked it).
- **Start Doing:** Running full CI test+coverage locally before PRs touching `guess.py`, and scoping fresh wave-specific contexts.

### Overseer / Coordinator
- **Keep Doing:** Strict PO approval gates on Step 4 test locks and formal GitHub Releases (`v1.2.0`).
- **Stop Doing:** Doing team-assigned reviews, release-note checks, or backlog re-audits solo instead of delegating to the real subagents.
- **Architectural Trigger Note (R4):** Consider splitting the pure engine (`engine.py`) from the CLI (`guess.py`) once `DEV-02`/`DEV-04` push `guess.py` past ~250 lines (currently `219` lines).

---

## Linked Backlog Items

Existing items in [`docs/backlog.md`](../backlog.md) plus the 4 new agreed Release 3 retrospective follow-ups (`MNT-38`–`MNT-41`):

| ID | Backlog Title | R3 Retro Tie-in | Lead Role | Status |
| :--- | :--- | :--- | :--- | :--- |
| [`MNT-32`](../backlog.md#mnt-32--add-stdlib-markdown-relative-link-checker--fix-readmemd72-81-prose-nit) | Add stdlib Markdown relative-link checker + fix `README.md:72-81` prose nit | QA Tester + Reviewer: pair automated link checking with `MNT-37` split and doc audits | Reviewer | Existing (`Backlog`) |
| [`MNT-36`](../backlog.md#mnt-36--scope-based-at-runner--reuse-first-policy) | Scope-based AT runner & reuse-first policy | QA Tester: apply Test Pyramid Guardrail and scope AT runs to changed/added files | QA Tester | Existing (`Backlog`) |
| [`MNT-37`](../backlog.md#mnt-37--split-done-items-from-docsbacklogmd-into-compact-docsfeaturesmd-with-code--test-links) | Split `Done` items from `docs/backlog.md` into compact `docs/features.md` with code & test links | QA Tester + Architect: link shipped capabilities to locked test classes and trim backlog context | Architect | Existing (`Backlog`) |
| [`MNT-38`](../backlog.md#mnt-38--add-requirements-devtxt-pinning-coverage78-for-localci-parity) | Add `requirements-dev.txt` pinning `coverage>=7,<8` for local/CI parity | Engineer + QA Tester: PR #21 first push (`7ae9663`) hit `82% < --fail-under=90` in CI because the local env lacked `coverage` | Engineer | `Backlog` |
| [`MNT-39`](../backlog.md#mnt-39--add-release-tag-accuracy-gate-to-playbookspr-checklistmd) | Add Release-Tag Accuracy Gate to `playbooks/pr-checklist.md` | Reviewer: prevent release-note/SHA drift (PR #22 shipped `r3-final.md` pointing at `7de5eff` while targeting `6e0fbea`) | Reviewer | `Backlog` |
| [`MNT-40`](../backlog.md#mnt-40--add-adr-002-webapi-boundary--shared-json-conformance-vectors) | Add `ADR-002` web/API boundary & shared JSON conformance vectors | Architect: keep static JS (`DEV-03` Option A) and Python backend (`DEV-10` Option B) identical to `guess.py` | Architect | `Backlog` |
| [`MNT-41`](../backlog.md#mnt-41--add-dev-04-safety--moderation-spec-docsleaderboard-safetymd) | Add `DEV-04` Safety & Moderation Spec (`docs/leaderboard-safety.md`) | Reviewer: lock XSS escaping, 30-char cap, control-char/newline stripping, and profanity moderation before `DEV-04` / `DEV-10` code | Reviewer | `Backlog` |
