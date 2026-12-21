# Release 1 Retrospective Notes — `v1.0.0` ("Baseline Safety & Test Net")

- **Release:** Release 1 — `v1.0.0` ("Baseline Safety & Test Net")
- **Date:** `2026-12-21`
- **Baseline:** `a56cb78`
- **PRs covered:** PR #3 → PR #10 + formal release `v1.0.0`
- **Format:** Starfish Retrospective (`Keep Doing` · `More Of` · `Less Of` · `Stop Doing` · `Start Doing`)
- **Placement rationale:** Unanimous team vote (4/4) — mirrors `docs/adr/` and `docs/release-notes/`

---

## Consolidated Starfish Summary

Cross-team synthesis of the sharpest Release 1 learnings:

### Keep Doing
- **ATDD contract locking & Step 2 shortcut audits before coding:** Consistently caught real issues early (`coverage html`, package-less `tests/acceptance/`, Unicode `"²"` / `"١"` bypasses, PR #3 case-collision & YAML comment regexes, and `MNT-03`/`MNT-09` red-on-base risk).
- **Clear test-layer separation & direct evidence:** Keeping characterization unit tests (`test_guess.py`: `MNT-03`/`MNT-09`) distinct from red-on-base acceptance tests (`tests/acceptance/`: `MNT-04`), reading exact repo files before planning, citing `file:line` evidence, and directly inspecting acceptance tests during Step 6.
- **Explicit dependency & `CODEOWNERS` mapping:** Calling out cross-item couplings (`MNT-03`↔`MNT-08` emojis, `MNT-05`↔`MNT-07` workflow pin, `MNT-13` ordering) and isolating docs/CI/audit PRs from `guess.py` edits.
- **Full-team parallel delegation & real `gh` CLI automation:** Using all 4 roles in parallel and driving PR creation, CI watching, real coverage collection, meaningful merges, and `v1.0.0` release publication via `gh` CLI (`C:\Program Files\GitHub CLI\gh.exe`).

### More Of
- **Upfront test-layer tagging & shortcut guards:** Tagging `tests/acceptance/` vs. `test_*.py` vs. docs/checklists before `Ready`, naming explicit deferred edge cases in refinement, and writing explicit Step 0 shortcut guards (e.g., `"١"`).
- **Real shell/test execution via `EnableWriteTools: true`:** Ensuring `QA Tester` and `Engineer` verify real `unittest`/`coverage` exit codes rather than bouncing back `UNVERIFIED`.
- **Complete, single-packet Step 6 handoffs:** Bundling `git status`, `git diff`, and exact new/modified `tests/acceptance/` paths upfront, and flagging cross-item invariants (`ADR-001` emoji contract) before coding.
- **Tightly coupled same-file PR batching & backlog capture:** Bundling related edits to the same file into one PR (`MNT-14`+`MNT-02` in `README.md`, `MNT-03`+`MNT-09` in `test_guess.py`) and routing newly spotted gaps directly into `docs/backlog.md`.
- **Plain-English PO updates & pre-publish approval:** Replacing cryptic shorthand (e.g., `R1 W2`), showing exact PR/release text for PO approval *before* publishing, and maintaining live "who is doing what" team boards.

### Less Of
- **Unverified or relayed round-trips:** Reducing read-only `QA Tester` / `Engineer` passes that return `UNVERIFIED`, and avoiding reliance on parent-relayed summaries when a test file path isn't explicitly named.
- **Late contract & prose drift:** Avoiding unannounced scope creep between Step 0 and Step 1 (secret-ignore rules added during Step 1), leaving tiny contract details (whitespace/Unicode, `--fail-under` buffer math) to late confidence checks, and letting small prose nits linger (`README.md:72-81` "6-step loop" vs. 7 bullets).
- **Fragile raw-text YAML assertions:** Preferring comment-stripped, order-aware checks over brittle raw regexes.
- **Incomplete local tool checks & missed dispatches:** Checking standard Windows install paths (`C:\Program Files\GitHub CLI\gh.exe`) before assuming a tool is missing, and ensuring mentioned commands (`gh pr checks --watch`, `invoke_subagent`) are actually fired in the same turn.

### Stop Doing
- **Over-relying on mocked or indirect checks:** Stopping reliance solely on mocked `builtins.print` tests for real terminal behavior (`cp1252` `MNT-08`), treating optional/unverified CI steps (pre-PR #3 `htmlcov/` upload no-op) as working without checking output, or assuming read-only design roles can verify local runtime/git state.
- **Using one-time scans as CI substitutes:** Stopping treatment of the case-sensitive `git log --all -G` regex (`MNT-01`) as a substitute for dedicated automated CI secret scanning (`MNT-06`).
- **Parallel collisions & repeated overhead:** Stopping parallel items from targeting the same file (`README.md`, `python-tests.yml`), deferring `.github/pull_request_template.md` while repeating the same handoff packet every PR, and re-litigating the same local Python/`coverage` mismatch across multiple assessments.
- **Bypassing team process:** Stopping solo runs of team-assigned audits, proposing `Engineer` start before ATDD, or suggesting drive-by edits outside the backlog.

### Start Doing
- **Standardized `Test Target` & runtime fields:** Adding a `Test Target` line to every backlog item before `Ready` (`MNT-16`), `Test Placement` / `Verification Runtime` fields on QA cards/handoffs, and a quick wave-entry confidence check before each wave.
- **Early R2 security & workflow hygiene:** Prioritizing `MNT-06` (`gitleaks` CI scanning) and `.github/pull_request_template.md` (`MNT-19`) early in R2, and explicitly tracking `CODEOWNERS`-sensitive PRs in handoffs.
- **Real-terminal smoke checks & release docs:** Keeping a tiny real-terminal smoke check (Windows `cp1252`/UTF-8, replay, exit) from R2 onward (`MNT-20`), wiring `EnableWriteTools: true` for implementation passes so edits + checks return real exit codes in one turn (`MNT-18`), and recording `docs/release-process.md` / `CHANGELOG.md` (`MNT-24`) in R2.
- **Consistent backlog & approval discipline:** Routing every new finding straight into `docs/backlog.md` (e.g., Node.js 20 warning → `MNT-15`), always attaching complete Step 6 handoff packets (`MNT-17`), and pausing for PO sign-off on PR/release copy.

---

## Role-by-Role Starfish Notes

### Architect
- **Keep Doing:** ATDD Step 0 contract locking + Step 2 shortcut audits before coding (caught `coverage html`, package-less `tests/acceptance/`, `"١"` bypass, `MNT-03`/`MNT-09` red-on-base risk). Explicit dependency & `CODEOWNERS` mapping (`MNT-03`↔`MNT-08` emojis, `MNT-05`↔`MNT-07` workflow pin, `MNT-13` ordering).
- **More Of:** Pre-flight test-layer tagging (`tests/acceptance/` vs. `test_*.py` vs. docs). Explicit edge-case shortcut guards in Step 0 (e.g., `"١"`).
- **Less Of:** Unannounced scope creep between Step 0 and Step 1 (secret-ignore rules added during Step 1). Raw-text YAML assertions (prefer comment-stripped, order-aware checks).
- **Stop Doing:** Assuming read-only design roles can verify local runtime/git state. Letting multiple items target the same file (`README.md`, `python-tests.yml`) in parallel.
- **Start Doing:** Adding a `Test Target` line to every backlog item before `Ready`. Quick wave-entry confidence checks before each wave.

### QA Tester
- **Keep Doing:** Separating characterization unit tests (`test_guess.py`: `MNT-03`/`MNT-09`) from red-on-base acceptance tests (`tests/acceptance/`: `MNT-04`). Exact `file:line` evidence and boundary-focused test plans (`49`/`50`/`51`, Unicode `"²"`, `"  YES  "` reset).
- **More Of:** Real shell/test execution via `EnableWriteTools: true` so QA verifies actual `unittest`/`coverage` output. Explicit deferred-edge-case lists in refinement.
- **Less Of:** Read-only QA round-trips that return `UNVERIFIED`. Leaving tiny contract details (whitespace/Unicode, `--fail-under` buffer math) to late confidence checks.
- **Stop Doing:** Relying solely on mocked `builtins.print` tests as implicit confidence for real terminal behavior (`cp1252` `MNT-08`). Treating optional/unverified CI steps (pre-PR #3 `htmlcov/` upload no-op) as working without checking output.
- **Start Doing:** Adding `Test Placement` and `Verification Runtime` fields to QA backlog cards/handoffs. Keeping a tiny real-terminal smoke check (Windows `cp1252`/UTF-8, replay, exit) from R2 onward.

### Reviewer
- **Keep Doing:** ATDD Step 2 shortcut audits before coding (PR #3 case-collision & YAML comment regexes, `MNT-04` literal `"²"`/`"١"` shortcut). Direct `read_file` verification of acceptance tests on Step 6.
- **More Of:** Bundling `git status`, `git diff`, and exact new/modified `tests/acceptance/` paths in the first Step 6 handoff packet. Calling out cross-item invariants before coding (`ADR-001` emoji contract).
- **Less Of:** Relying on parent-relayed summaries when a test file path isn't named. Leaving tiny prose nits to linger (`README.md:72-81` "6-step loop" vs. 7 bullets).
- **Stop Doing:** Treating case-sensitive `git log --all -G` regex (`MNT-01`) as a substitute for dedicated CI secret scanning (`MNT-06`). Deferring `.github/pull_request_template.md` while repeating the same handoff packet every PR.
- **Start Doing:** Prioritizing `MNT-06` (`gitleaks` CI scanning) and `.github/pull_request_template.md` (`MNT-19`) early in R2. Tracking `CODEOWNERS`-sensitive PRs explicitly in handoffs.

### Engineer
- **Keep Doing:** Reading exact repo files before planning (caught `acceptance-check.yml` trap and `guess.py` parallel conflict). Separating docs/CI/audit PRs from `guess.py` edits.
- **More Of:** Bundling tightly coupled same-file edits into one PR (`MNT-14`+`MNT-02` in `README.md`, `MNT-03`+`MNT-09` in `test_guess.py`). Tracking newly spotted gaps in `docs/backlog.md`.
- **Less Of:** Running `Engineer` subagents without write/exec tools when verification is needed.
- **Stop Doing:** Re-litigating the same local Python/`coverage` mismatch across multiple assessments.
- **Start Doing:** Wiring `EnableWriteTools: true` for implementation passes so edits + checks return real exit codes in one turn. Recording `docs/release-process.md` / `CHANGELOG.md` (`MNT-24`) in R2.

### Overseer / Coordinator
- **Keep Doing:** Using `gh` CLI (`C:\Program Files\GitHub CLI\gh.exe`) to open PRs, watch CI checks, pull real coverage numbers, merge with meaningful commit messages, and publish formal releases (`v1.0.0`). Delegating real parallel team work across all 4 roles.
- **More Of:** Plain-English PO updates (no cryptic shorthand like `R1 W2`), showing exact PR/release text for PO approval *before* publishing, and live "who is doing what" team boards.
- **Less Of:** Assuming a tool isn't installed after only checking `PATH` (check standard Windows paths like `C:\Program Files\GitHub CLI\gh.exe` first), and forgetting to fire mentioned commands (`gh pr checks --watch`, `invoke_subagent`) in the same turn.
- **Stop Doing:** Running team-assigned audits solo, proposing `Engineer` start before ATDD, or suggesting drive-by edits outside the backlog.
- **Start Doing:** Routing every new finding straight into `docs/backlog.md` (e.g., Node.js 20 warning → `MNT-15`), always attaching complete Step 6 handoff packets, and pausing for PO sign-off on PR/release copy.

---

## Linked Backlog Action Items

All action items below are tracked in [`docs/backlog.md`](../backlog.md):

| ID | Backlog Title | Retro Source / Tie-in | Lead Role |
| :--- | :--- | :--- | :--- |
| [`MNT-06`](../backlog.md#mnt-06--add-automated-secret-scanning-to-pr-ci-gitleaks-or-equivalent) | Add automated secret scanning to PR CI (`gitleaks` or equivalent) | Reviewer: replace one-time `git log` regex (`MNT-01`) with dedicated CI scanning early in R2 | Engineer |
| [`MNT-15`](../backlog.md#mnt-15--bump-github-actions-checkout-setup-python-to-nodejs-24-native-majors) | Bump GitHub Actions (`checkout`, `setup-python`) to Node.js 24-native majors | Overseer / Coordinator: route PR #5 Node.js 20 deprecation warning straight into backlog | Engineer |
| [`MNT-16`](../backlog.md#mnt-16--add-explicit-test-target-field-to-backlog-card--atdd-step-0-template) | Add explicit `Test Target` field to backlog card & ATDD Step 0 template | Architect + QA Tester: tag `tests/acceptance/` vs. `test_*.py` vs. docs before `Ready` | Architect |
| [`MNT-17`](../backlog.md#mnt-17--standardize-reviewer-step-6-handoff-packet-in-playbookspr-checklistmd) | Standardize Reviewer Step 6 handoff packet in `playbooks/pr-checklist.md` | Reviewer + Overseer: always bundle `git status`, `git diff`, and exact `tests/acceptance/` paths | Reviewer |
| [`MNT-18`](../backlog.md#mnt-18--document-local-bootstrap-check--antigravity-define_subagent-flag-matrix) | Document local bootstrap check & Antigravity `define_subagent` flag matrix | Engineer + QA Tester: enable `EnableWriteTools: true` and avoid `UNVERIFIED` round-trips | Engineer |
| [`MNT-19`](../backlog.md#mnt-19--add-githubpull_request_templatemd) | Add `.github/pull_request_template.md` | Reviewer: stop repeating the same handoff packet every PR; track `CODEOWNERS` & `Test Target` | Reviewer |
| [`MNT-20`](../backlog.md#mnt-20--add-short-test-strategy-note) | Add short Test Strategy note | QA Tester: document `test_guess.py` vs. `tests/acceptance/`, `htmlcov/`, and real-terminal smoke check | QA Tester |
| [`MNT-24`](../backlog.md#mnt-24--add-changelogmd--docsrelease-processmd) | Add `CHANGELOG.md` & `docs/release-process.md` | Engineer: capture formal release cutting, tagging, and release-note steps in R2 | Engineer |
| [`MNT-27`](../backlog.md#mnt-27--unmocked-cli-subprocess-smoke-test) | Unmocked CLI subprocess smoke test | QA Tester: real `stdin`/`stdout` smoke test exercising `if __name__ == "__main__":` via `subprocess.run` | QA Tester |
| [`MNT-28`](../backlog.md#mnt-28--pin-github-actions-uses-to-immutable-commit-shas) | Pin GitHub Actions (`uses:`) to immutable commit SHAs | Reviewer: harden workflow supply-chain security alongside/after `MNT-15` | Reviewer / Engineer |
| [`MNT-29`](../backlog.md#mnt-29--add-actionlint-workflow-validation-in-ci) | Add `actionlint` workflow validation in CI | QA Tester: replace brittle raw-text YAML assertions with automated workflow validation | QA Tester |
| [`MNT-30`](../backlog.md#mnt-30--add-wave-entry-confidence--file-ownership-checklist-to-docsorchestration-guidemd) | Add wave-entry confidence & file-ownership checklist to `docs/orchestration-guide.md` | Architect: prevent parallel same-file collisions and confirm `Test Target` before each wave | Architect |
| [`MNT-31`](../backlog.md#mnt-31--add-stdlib-pre-flight-environment-checker-scriptspreflightpy) | Add stdlib pre-flight environment checker (`scripts/preflight.py`) | Engineer: check Python `3.12`, `coverage`, and standard Windows install paths (incl. `gh.exe`) | Engineer |
| [`MNT-32`](../backlog.md#mnt-32--add-stdlib-markdown-relative-link-checker--fix-readmemd72-81-prose-nit) | Add stdlib Markdown relative-link checker + fix `README.md:72-81` prose nit | Reviewer: prevent silent doc-link rot and resolve lingering "6-step loop" vs. 7 bullets mismatch | Reviewer |
