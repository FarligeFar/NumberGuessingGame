# Release Notes — Release 2 (Final)

- **Release:** Release 2 (*"Rock-Solid Game & Hardened CI"*) — **Final**
- **Baseline Commit:** `6f750fd` (`main`, post-PR #17)
- **Date:** `2026-12-21`
- **Status:** Complete / Shipped (9/9 planned scope items — 10 backlog IDs delivered across PR #13 → PR #17)

---

## Overview & Highlights

Release 2 hardens both the CLI game and the CI pipeline, fixes long-standing edge-case bugs, and decouples the core game engine behind the `ADR-001` contract:

- **Docs attribution & PR workflow hygiene** (`MNT-33`, `MNT-19`): Credited and linked the `ai-dev-team` origin repository in `README.md`, and added `.github/pull_request_template.md` to standardize PR handoffs and ATDD verification receipts.
- **Unmocked CLI smoke testing** (`MNT-27`): Added real `subprocess.run` CLI verification in `test_guess.py` exercising `if __name__ == "__main__":` and real `stdin`/`stdout`.
- **Core CLI hardening** (`MNT-08`, `MNT-10`, `MNT-11`): Fixed Windows `cp1252` emoji encoding crashes at the stdout boundary without stripping `check_guess()` emojis, replaced recursive `play_game()` replay with an iterative loop (`O(1)` stack depth), and rejected out-of-range guesses (`< 1` or `> 100`) without penalizing attempts.
- **Hardened, Node.js 24-native CI & automated secret scanning** (`MNT-15`, `MNT-28`, `MNT-06`): Upgraded GitHub Actions to Node.js 24-native majors (**zero Node.js 20 deprecation warnings**), pinned all external `uses:` references to immutable 40-character commit SHAs, and added read-only `gitleaks` PR secret scanning.
- **Decoupled core game engine** (`MNT-13`): Separated pure guessing, validation, and round logic from CLI I/O (`input`/`print`/`random`) behind the `ADR-001` contract while preserving backward-compatible `guess` entrypoints.

---

## Delivered Items

| ID | PR / Commit | Summary | Group / Labels | Lead |
| :--- | :--- | :--- | :--- | :--- |
| **`MNT-33`** | PR #13 (merged `a4eb329`) | Credited and documented `ai-dev-team` origins in `README.md`. | Maintenance · `docs` | Engineer |
| **`MNT-19`** | PR #13 (merged `a4eb329`) | Added `.github/pull_request_template.md` for consistent PR handoffs. | Maintenance · `docs`, `devex` | Reviewer |
| **`MNT-27`** | PR #13 (merged `a4eb329`) | Added unmocked CLI subprocess smoke test in `test_guess.py` exercising `__main__` and real `stdin`/`stdout`. | Maintenance · `test`, `ci` | QA Tester |
| **`MNT-08`** | PR #14 (merged `27c798c`) | Fixed Windows non-UTF-8 (`cp1252`) emoji `UnicodeEncodeError` at the CLI stdout boundary. | Maintenance · `bug`, `tech` | Engineer |
| **`MNT-10`** | PR #15 (merged `2879560`) | Refactored recursive `play_game()` replay into an iterative loop. | Maintenance · `tech`, `bug` | Engineer |
| **`MNT-11`** | PR #16 (merged `6b73037`) | Validated out-of-range guesses (`1–100`) without penalizing attempts. | Maintenance · `bug`, `test` | Engineer |
| **`MNT-15`** | PR #17 (merged `6f750fd`) | Upgraded GitHub Actions (`checkout`, `setup-python`) to Node.js 24-native majors. | Maintenance · `ci`, `tech` | Engineer |
| **`MNT-28`** | PR #17 (merged `6f750fd`) | Pinned GitHub Actions (`uses:`) to immutable 40-character commit SHAs. | Maintenance · `security`, `ci` | Reviewer / Engineer |
| **`MNT-06`** | PR #17 (merged `6f750fd`) | Added automated read-only PR secret scanning (`gitleaks` `v3.0.0`). | Maintenance · `security`, `ci` | Engineer |
| **`MNT-13`** | PR #17 (merged `6f750fd`) | Decoupled core game logic from CLI I/O (`input`/`print`/`random`) behind `ADR-001`. | Maintenance · `tech`, `test` | Engineer |

---

## Verification & Coverage Summary

- **Unit tests:** `6/6` passing (`green`)
- **Acceptance tests:** `27/27` passing (`green`)
- **Measured CI coverage:** `92%` total (`160` stmts, `13` miss — passing `--fail-under=90`)
  - `guess.py`: `87%`
  - `test_guess.py`: `98%`
- **CI checks:** **3/3 green** (`test`, `verify-acceptance`, `gitleaks` `v3.0.0`)
- **Runtime deprecation notices:** **Zero Node.js 20 deprecation warnings**

---

## Upgrade / Migration Notes

- **None breaking for CLI usage.** Existing `python guess.py`, `guess.check_guess()`, and `guess.play_game()` behavior remains backward-compatible.
- **New pure engine exports:** Core game-engine exports following `ADR-001` are now available directly on `guess` (`MNT-13`) for decoupled callers and tests.
