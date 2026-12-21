# Release 2 Retrospective Notes — "Rock-Solid Game & Hardened CI"

- **Release:** Release 2 — "Rock-Solid Game & Hardened CI"
- **Date:** `2026-12-21`
- **Baseline:** `6f750fd`
- **PRs covered:** PR #13 → PR #17
- **Items delivered:** 9/9 (`MNT-33`, `MNT-19`, `MNT-27`, `MNT-08`, `MNT-10`, `MNT-11`, `MNT-15` + `MNT-28` bundled, `MNT-06`, `MNT-13`)
- **Format:** Starfish Retrospective (`Keep Doing` · `More Of` · `Less Of` · `Stop Doing` · `Start Doing`)
- **Placement:** Mirrors `docs/retrospectives/R1-retrospective-notes.md`, `docs/adr/`, and `docs/release-notes/`

---

## Consolidated Starfish Summary

Cross-team synthesis of the sharpest Release 2 learnings:

### Keep Doing
- **File-ownership sequencing & same-file bundling:** Serializing `guess.py` edits (`MNT-08` → `MNT-10` → `MNT-11` → `MNT-13`) and bundling CI workflow edits (`MNT-15` + `MNT-28`) eliminated merge friction and delivered high-leverage foundation work cleanly (`MNT-06`, `MNT-19`, `MNT-27`, `MNT-13`).
- **End-to-end ATDD with zero shortcuts:** Executing red-on-base → shortcut audit → PO lock → minimal implementation → parallel `Reviewer` + `QA Tester` verification → green CI merge (`test`, `verify-acceptance`, `gitleaks`, `92%` coverage), while preserving explicit cross-item invariants (`MNT-03`↔`MNT-08` emoji strings at the I/O boundary).
- **Clear test-layer separation & complete Step 6 packets:** Keeping `tests/acceptance/` (red-on-base) distinct from `test_guess.py` (characterization), exercising real unmocked subprocesses (`MNT-27`, `MNT-08` `cp1252` + `PYTHONUTF8=0`), and bundling `git status`, exact diffs, and named `tests/acceptance/` paths upfront.
- **Exact CI/SHA hygiene via `gh` CLI:** Resolving immutable 40-char commit SHAs, watching all 3 checks, reading real coverage (`92%` total), and deferring nice-to-haves (`MNT-29` `actionlint`) out of R2.

### More Of
- **Parallelizing strictly disjoint file sets:** Running `MNT-33` + `MNT-19` vs. `MNT-27` vs. `MNT-08` tests, and `MNT-15` + `MNT-28` + `MNT-06` workflows vs. `MNT-13` engine made R2 noticeably faster and cleaner than R1.
- **Unmocked runtime verification paired with bug fixes:** Combining real subprocess smoke tests (`MNT-27`, `MNT-08` `cp1252`) with bug fixes and running QA verification inside shell-enabled subagents (`EnableWriteTools: true`).
- **Decoupling before feature stacking & closing small deferred notes:** Landing `MNT-13` ahead of `DEV-01`–`DEV-04`, reusing `.github/pull_request_template.md` (`MNT-19`), same-file bundling (`MNT-15` + `MNT-28`), and folding small Reviewer notes into clean refactors (`MNT-13` narrowing `except Exception:` at `guess.py:143`).
- **Tight, shippable release scopes:** Keeping R2 focused so it cleanly unlocks R3 `DEV-*` work.

### Less Of
- **Long-lived read-only threads disconnected from diffs/runtime:** Avoiding multi-release read-only `QA Tester` / `Engineer` threads that lack direct access to PR diffs, write/exec tools, or live test receipts.
- **Contract, doc & backlog drift:** Keeping `ADR-001` and `docs/architecture.md` (`MNT-25`) aligned with `MNT-13`, linking `MNT-20` to new test layers (`MNT-27`, `MNT-13`), trimming backlog sprawl (`MNT-01`–`MNT-33`), and recording a 1-line note on whether Step 2 shortcut-audit tightenings were applied.
- **Lingering superseded PRs & overloaded states:** Closing superseded PRs promptly (e.g., `PR #12` left open after `PR #13` carried its `MNT-33` backlog entry) and resolving `submit_guess()` post-finish semantics (`status="invalid"` on a lost finished round) once `DEV-01` adds real loss states.

### Stop Doing
- **Regressing CI security hygiene:** Never shipping workflows with mutable `@vX` tags (hold the `MNT-28` 40-char SHA + `MNT-06` `gitleaks` baseline).
- **Deferring readiness & tool-wiring basics:** Stopping deferrals on public-readiness decisions (`MNT-22` `LICENSE`, `MNT-23` `SECURITY.md`) as `DEV-03`/`DEV-04` approach, and stopping deferral of `MNT-18` (write-tool wiring matrix) across releases.
- **Unverified claims & brittle PowerShell quoting:** Never conflating "scoping complete" with "QA verified" without shell/diff access, never commenting on PR internals without reading the final merged diff, and stopping complex inline markdown quoting in `gh pr create` on PowerShell (use `--fill` or `--body-file` consistently).

### Start Doing
- **Ready-for-R3 Architecture, Test & Public-Readiness Gates:** Running a crisp Architecture Gate before `DEV-01`–`DEV-04`, updating `docs/architecture.md` (`MNT-25`) immediately post-`MNT-13`, locking `Test Target` + `Test Strategy` (`MNT-16` / `MNT-20`) before R3/R4, and enforcing `MNT-19`, `SECURITY.md` (`MNT-23`), and `LICENSE` (`MNT-22`) ahead of public/online features (`DEV-03`, `DEV-04`, `DEV-09`).
- **Fresh wave-scoped execution contexts:** Spawning fresh wave-scoped `qa-tester-exec` / `engineer-exec` sessions (`EnableWriteTools: true`) per release wave so old read-only threads aren't asked about new diffs.
- **Prompt release closeout & lightweight side-cars:** Running formal R2 closeout docs (`docs/backlog.md` statuses + `docs/release-notes/r2-final.md`) and closing superseded PRs immediately at release end; adding `actionlint` (`MNT-29`) or a SHA-resolution note when bumping actions; picking up `MNT-24` / `MNT-31` only as small R3 side-cars.

---

## Role-by-Role Starfish Notes

### Architect
- **Keep Doing:** Wave-based sequencing & file-conflict prevention (`MNT-08`→`MNT-10`→`MNT-11`→`MNT-13`, bundling `MNT-15`+`MNT-28`). Explicit cross-item invariants before coding (`MNT-03`↔`MNT-08` emoji strings preserved at I/O boundary).
- **More Of:** Pairing real-runtime smoke tests with bug fixes (`MNT-27` + `MNT-08`). Tight, shippable release scopes cleanly unlocking R3 `DEV-*` work.
- **Less Of:** Leaving contract/ADR updates for after the refactor (keep `ADR-001` and `docs/architecture.md` `MNT-25` in sync with `MNT-13`). Backlog sprawl before scoping (`MNT-01`–`MNT-33` — trim/archive promptly).
- **Stop Doing:** Deferring public-readiness decisions (`MNT-22` `LICENSE`, `MNT-23` `SECURITY.md`) once `DEV-03`/`DEV-04` approach. Commenting on PR internals without reading the final merged diff.
- **Start Doing:** Running a crisp "Ready-for-R3 Architecture Gate" before `DEV-*` kickoff (`DEV-01`–`DEV-04`). Updating `docs/architecture.md` (`MNT-25`) immediately post-`MNT-13`.

### QA Tester
- **Keep Doing:** Separating `tests/acceptance/` (red-on-base) from `test_guess.py` (characterization). Deferring nice-to-haves (`MNT-29` `actionlint`) out of R2.
- **More Of:** Unmocked end-to-end / subprocess testing (`MNT-27`, `MNT-08` `cp1252`). Running QA verification in a shell-enabled subagent (`EnableWriteTools: true`).
- **Less Of:** Long-lived read-only QA threads across multiple releases without direct access to PR diffs or live test receipts. Deferring `MNT-20` while adding new test layers (`MNT-27`, `MNT-13`).
- **Stop Doing:** Conflating "scoping complete" with "QA verified" when a QA subagent has no shell/diff access. Leaving `MNT-20` unlinked from new R2 test patterns.
- **Start Doing:** Locking `Test Target` + `Test Strategy` (`MNT-16` / `MNT-20`) before R3/R4 (`DEV-01`, `DEV-03`, `DEV-04`). Spawning a fresh QA execution session (`EnableWriteTools: true`) per release wave.

### Reviewer
- **Keep Doing:** Bundling `git status`, exact diffs, and named `tests/acceptance/` paths on Step 6 requests. Real unmocked subprocess tests (`MNT-27`, `MNT-08` `cp1252` + `PYTHONUTF8=0`).
- **More Of:** Same-file bundling wins (`MNT-15` + `MNT-28`). Closing small deferred Reviewer notes inside clean refactors (`MNT-13` narrowing `except Exception:` at `guess.py:143`).
- **Less Of:** Letting Step 2 shortcut-audit tightenings pass silently without a 1-line note on whether they were applied. Leaving `submit_guess()` post-finish semantics overloaded (`status="invalid"` on a lost finished round) once `DEV-01` adds real loss states.
- **Stop Doing:** Shipping workflows with mutable `@vX` tags (never regress from `MNT-28` 40-char SHAs + `MNT-06` `gitleaks`).
- **Start Doing:** Enforcing PR template usage (`MNT-19`) plus `SECURITY.md` (`MNT-23`) + `LICENSE` (`MNT-22`) before R3/R4 public/online features (`DEV-03`, `DEV-04`, `DEV-09`). Adding `actionlint` (`MNT-29`) or a SHA-resolution note when bumping actions.

### Engineer
- **Keep Doing:** File-ownership sequencing on `guess.py` (`MNT-08`→`MNT-10`→`MNT-11`→`MNT-13`) and bundling CI workflow edits (`MNT-15`+`MNT-28`). Shipping high-leverage foundation work early (`MNT-06`, `MNT-19`, `MNT-27`, `MNT-13`).
- **More Of:** Decoupling (`MNT-13`) before stacking feature PRs (`DEV-01`–`DEV-04`). Reusing `.github/pull_request_template.md` (`MNT-19`) and explicit PR bundling.
- **Less Of:** Keeping Engineer planning/retro subagents disconnected from PR diffs and write/exec tools.
- **Stop Doing:** Deferring `MNT-18` (write-tool wiring matrix) across releases.
- **Start Doing:** Updating `docs/architecture.md` (`MNT-25`) right at the start of R3. Picking up lightweight `MNT-24` / `MNT-31` devex items only as small R3 side-cars.

### Overseer / Coordinator
- **Keep Doing:** Running ATDD end-to-end with zero shortcuts (red-on-base → shortcut audit → PO lock → minimal implementation → parallel Reviewer + QA verification → green CI merge). Using `gh` CLI to resolve exact immutable commit SHAs, watch all 3 CI checks (`test`, `verify-acceptance`, `gitleaks`), read real coverage (`92%` total), and merge cleanly.
- **More Of:** Parallelizing strictly disjoint file sets (`MNT-33`+`MNT-19` vs. `MNT-27` vs. `MNT-08` tests; `MNT-15`+`MNT-28`+`MNT-06` workflows vs. `MNT-13` engine), which made R2 noticeably faster and cleaner than R1.
- **Less Of:** Letting superseded PRs linger (`PR #12` left open after `PR #13` carried its `MNT-33` backlog entry).
- **Stop Doing:** Passing `gh pr create` markdown bodies with complex inline quoting in PowerShell (use `--fill` or `--body-file` consistently).
- **Start Doing:** Running formal R2 closeout docs (`docs/backlog.md` statuses + `docs/release-notes/r2-final.md`) and closing superseded PRs immediately when a release completes, and spawning fresh wave-scoped `qa-tester-exec`/`engineer-exec` contexts per release so old read-only threads aren't asked about new diffs.

---

## Linked Existing Backlog Items for R3 Consideration

All items below are already tracked in [`docs/backlog.md`](../backlog.md):

| ID | Backlog Title | R2 Retro Tie-in | Lead Role |
| :--- | :--- | :--- | :--- |
| [`MNT-16`](../backlog.md#mnt-16--add-explicit-test-target-field-to-backlog-card--atdd-step-0-template) | Add explicit `Test Target` field to backlog card & ATDD Step 0 template | QA Tester: lock `Test Target` before R3/R4 `DEV-*` work | Architect |
| [`MNT-18`](../backlog.md#mnt-18--document-local-bootstrap-check--antigravity-define_subagent-flag-matrix) | Document local bootstrap check & Antigravity `define_subagent` flag matrix | Engineer: stop deferring write-tool wiring matrix across releases | Engineer |
| [`MNT-20`](../backlog.md#mnt-20--add-short-test-strategy-note) | Add short Test Strategy note | QA Tester: tie new R2 test layers (`MNT-27`, `MNT-13`) into Test Strategy before R3/R4 | QA Tester |
| [`MNT-22`](../backlog.md#mnt-22--add-license-file-required-before-r3r4-public-distribution) | Add `LICENSE` file *(required before R3/R4 public distribution)* | Architect + Reviewer: resolve before `DEV-03`, `DEV-04`, `DEV-09` | Architect / PO |
| [`MNT-23`](../backlog.md#mnt-23--add-securitymd-vulnerability-reporting-policy-required-before-r3r4-online-play) | Add `SECURITY.md` vulnerability reporting policy *(required before R3/R4 online play)* | Architect + Reviewer: required before public/online R3/R4 features | Reviewer |
| [`MNT-24`](../backlog.md#mnt-24--add-changelogmd--docsrelease-processmd) | Add `CHANGELOG.md` & `docs/release-process.md` | Engineer: optional small R3 devex side-car | Engineer |
| [`MNT-25`](../backlog.md#mnt-25--add-docsarchitecturemd) | Add `docs/architecture.md` | Architect + Engineer: update immediately post-`MNT-13` at R3 kickoff | Architect |
| [`MNT-29`](../backlog.md#mnt-29--add-actionlint-workflow-validation-in-ci) | Add `actionlint` workflow validation in CI | QA Tester + Reviewer: deferred from R2; add alongside workflow bumps | QA Tester |
| [`MNT-31`](../backlog.md#mnt-31--add-stdlib-pre-flight-environment-checker-scriptspreflightpy) | Add stdlib pre-flight environment checker (`scripts/preflight.py`) | Engineer: optional small R3 devex side-car | Engineer |
| [`DEV-01`](../backlog.md#dev-01--configurable-difficulty--range--optional-max-attempts-limit) | Configurable difficulty / range & optional max-attempts limit | R3 core feature unlocked by `MNT-13`; resolve `submit_guess()` post-finish semantics | Engineer |
| [`DEV-02`](../backlog.md#dev-02--session-score--win-streak-tracking-across-replays-needs-po-shaping) | Session score & win-streak tracking across replays | R3 core feature unlocked by `MNT-10` & `MNT-13` | Architect |
| [`DEV-03`](../backlog.md#dev-03--web-based-ui-play-online-needs-po-shaping) | Web-based UI (play online) | Unblocked after R3 gates (`MNT-22`, `MNT-23`, `MNT-16`/`MNT-20`) | Architect / Engineer |
| [`DEV-04`](../backlog.md#dev-04--hi-score-list-leaderboard-needs-po-shaping) | Hi-score list (leaderboard) | Unblocked after R3 gates (`MNT-22`, `MNT-23`, `MNT-16`/`MNT-20`) | Engineer |
| [`MNT-34`](../backlog.md#mnt-34--give-submit_guess-a-dedicated-post-finish-status) | Give `submit_guess()` a dedicated post-finish status | Reviewer: replace overloaded `status="invalid"` (`guess.py:76-83`) before `DEV-01` adds real loss states | Engineer |
| [`MNT-35`](../backlog.md#mnt-35--promote-adr-001-from-proposed-to-accepted--sync-with-final-mnt-13-api) | Promote `ADR-001` from `Proposed` to `Accepted` & sync with final `MNT-13` API | Architect: prevent `ADR-001` drift now that `MNT-13` is live on `main` | Architect |
