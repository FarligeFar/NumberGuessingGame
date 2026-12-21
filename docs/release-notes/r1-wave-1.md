# Release Notes — Release 1, Wave 1

- **Release:** Release 1 (*"Baseline Safety & Test Net"*) — **Wave 1**
- **PR / Commit:** PR #5 — `release-1/wave-1` (`fed119f`)
- **Date:** `2026-12-21`
- **Status:** Shipped / Approved

---

## Overview & Highlights

Wave 1 establishes the project's front-door documentation, CI hardening, security baseline, and architectural contract before any changes touch `guess.py` in later waves:

- **Front-door documentation overhaul** (`MNT-14`, `MNT-02`) showcasing the game, Python `3.12` + `coverage` setup, AI Dev Team workflow, and ATDD-only policy.
- **Clean git history baseline** (`MNT-01`) with `0` secrets found across 14 commits.
- **Hardened PR CI workflows** (`MNT-05`) with safe `env:` SHA interpolation and pinned `coverage>=7,<8`.
- **Locked game-engine contract ADR** (`MNT-12`) ready to guide future decoupling (`MNT-13`) and new features (`DEV-01`–`DEV-04`).

---

## Delivered Items

| ID | Summary | Group / Labels | Lead |
| :--- | :--- | :--- | :--- |
| **`MNT-01`** | One-time git history secret & metadata scan across existing commits (`0` secrets found across 14 commits). | Maintenance · `security`, `tech` | Reviewer |
| **`MNT-02`** | Standardized local Python `3.12` + `coverage>=7,<8` devex setup documentation (coordinated with `MNT-14`). | Maintenance · `devex`, `docs` | Engineer |
| **`MNT-05`** | Hardened `.github/workflows/acceptance-check.yml` SHA interpolation via `env:` and pinned `coverage>=7,<8` in `.github/workflows/python-tests.yml`. | Maintenance · `ci`, `security`, `tech` | Engineer |
| **`MNT-12`** | Lightweight ADR defining the game-engine API contract, validation outcomes, and RNG/I/O injection strategy. | Maintenance · `docs`, `tech` | Architect |
| **`MNT-14`** | Rewrote `README.md` to showcase the game, testing/CI, AI dev team setup, ATDD workflow, and verified repo links. | Maintenance · `docs`, `devex` | Engineer |

---

## Verification & ATDD Receipt

- **Acceptance tests:** `8/8` passing (`green`)
- **Unit tests:** `1/1` passing (`green`)
- **Secret scan (`MNT-01`):** `0` secrets detected across `14` commits
- **Reviewer verdict:** `APPROVED`
- **Production code (`guess.py`):** Unchanged in Wave 1

---

## Known Non-Blocking Notice

- **Node.js 20 deprecation warning on GitHub Actions:** PR #5 surfaced a non-blocking warning for `actions/checkout` and `actions/setup-python` running on Node.js 20. No action is required for Wave 1; upgrading to Node.js 24-native majors is tracked in **`MNT-15`** (`docs/backlog.md`).

---

## Upgrade / Migration Notes

- **None (no breaking changes).** Contributors setting up locally should align with the documented `coverage>=7,<8` pin.
