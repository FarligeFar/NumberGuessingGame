# Release Notes — Release 1 (Final)

- **Release:** Release 1 (*"Baseline Safety & Test Net"*) — **Final**
- **Baseline Commit:** `fcfd3ee` (`main`, post-PR #9)
- **Date:** `2026-12-21`
- **Status:** Complete / Shipped (9 of 9 items delivered across PR #5, PR #7, PR #8, and PR #9)

---

## Overview & Highlights

Release 1 delivers a verified safety net, hardened CI pipeline, and clean documentation baseline for **NumberGuessingGame**:

- **Front-door documentation & devex alignment** (`MNT-14`, `MNT-02`): Rewrote `README.md` to showcase the game, Python `3.12` + `coverage>=7,<8` setup, AI Dev Team collaboration model, and ATDD-only policy.
- **Security & CI hardening** (`MNT-01`, `MNT-05`): Audited git history (`0` secrets across 14 commits), hardened `acceptance-check.yml` SHA interpolation via `env:`, and pinned `coverage>=7,<8` in `python-tests.yml`.
- **Locked game-engine contract** (`MNT-12`): Published the lightweight ADR defining public signatures, validation outcomes, and RNG/I/O injection rules.
- **Expanded test safety net** (`MNT-03`, `MNT-09`): Added direct unit tests for `check_guess()` boundary values and exact return strings, plus replay normalization (`yes`, `y`, `no`) and state-reset verification.
- **Unicode input bug fix** (`MNT-04`): Fixed invalid-input handling and attempt-counter accuracy — including the Unicode superscript `isdigit()` (`"²"`) crash — verified via red-on-base ATDD acceptance tests.
- **Enforced CI coverage floor** (`MNT-07`): Enabled `--fail-under=90` in `.github/workflows/python-tests.yml` so future coverage regressions fail CI automatically.

---

## Delivered Items

| ID | PR / Commit | Summary | Group / Labels | Lead |
| :--- | :--- | :--- | :--- | :--- |
| **`MNT-01`** | PR #5 (`fed119f`) | One-time git history secret & metadata scan (`0` secrets found across 14 commits). | Maintenance · `security`, `tech` | Reviewer |
| **`MNT-02`** | PR #5 (`fed119f`) | Standardized local Python `3.12` + `coverage>=7,<8` devex setup documentation. | Maintenance · `devex`, `docs` | Engineer |
| **`MNT-05`** | PR #5 (`fed119f`) | Hardened `acceptance-check.yml` SHA interpolation via `env:` and pinned `coverage>=7,<8`. | Maintenance · `ci`, `security`, `tech` | Engineer |
| **`MNT-12`** | PR #5 (`fed119f`) | Lightweight ADR defining the game-engine API contract, validation outcomes, and RNG/I/O injection strategy. | Maintenance · `docs`, `tech` | Architect |
| **`MNT-14`** | PR #5 (`fed119f`) | Rewrote `README.md` to showcase the game, testing/CI, AI dev team setup, ATDD workflow, and verified links. | Maintenance · `docs`, `devex` | Engineer |
| **`MNT-03`** | PR #7 (`ec2fd7f`, merged `fe9133d`) | Direct unit tests for `check_guess()` boundary values and exact return strings. | Maintenance · `test` | QA Tester |
| **`MNT-09`** | PR #7 (`ec2fd7f`, merged `fe9133d`) | Unit tests for replay flow (`yes`, `y`, `no`), normalization, and state reset. | Maintenance · `test`, `tech` | QA Tester |
| **`MNT-04`** | PR #8 (`aa0895c`, merged `60ad2c7`) | Fixed invalid input handling, attempt-counter accuracy, and Unicode `isdigit()` (`"²"`) crash (red-on-base ATDD). | Maintenance · `test`, `bug` | QA Tester |
| **`MNT-07`** | PR #9 (`75b28a4`, merged `fcfd3ee`) | Enforced CI coverage floor (`--fail-under=90`) in `.github/workflows/python-tests.yml`. | Maintenance · `ci`, `test` | Engineer |

---

## Verification & Coverage Summary

- **Unit tests:** `5/5` passing (`green`)
- **Acceptance tests:** `11/11` passing (`green`)
- **Measured CI coverage:** `95%` total · `90%` `guess.py`
- **CI coverage gate:** `--fail-under=90` active in `.github/workflows/python-tests.yml`
- **Coverage artifact:** `htmlcov/` generated and uploaded on CI runs
- **Secret scan (`MNT-01`):** `0` secrets detected across `14` commits

---

## Known Non-Blocking Notice

- **Node.js 20 deprecation warning on GitHub Actions:** CI runs surfaced a non-blocking warning for `actions/checkout` and `actions/setup-python` running on Node.js 20. No action is required for Release 1; upgrading to Node.js 24-native majors is tracked as **`MNT-15`** in [`docs/backlog.md`](../backlog.md).

---

## Upgrade / Migration Notes

- **None (no breaking changes).** Contributors setting up locally should align with the documented `coverage>=7,<8` pin.
