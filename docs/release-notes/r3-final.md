# Release Notes — Release 3 (Final)

- **Release:** Release 3 (*"Core Gameplay, Test Strategy & Readiness Gates"*) — **Final**
- **Baseline Commit:** `6e0fbea` (`main`, post-PR #22 — final Release 3 closeout)
- **Date:** `2026-12-21`
- **Status:** Complete / Shipped (`8/8` committed items across PR #19 → PR #22)

---

## Overview & Highlights

Release 3 delivers configurable core gameplay (`DEV-01`), hardens post-round state handling (`MNT-34`), establishes architecture and test strategy documentation (`MNT-25`, `MNT-20`, `MNT-35`), and adds automated workflow linting (`MNT-29`) and repository licensing (`MNT-22`):

- **Configurable gameplay & CLI flags** (`DEV-01`): Added `DIFFICULTY_PRESETS` (`easy`/`medium`/`hard`), stdlib `argparse` CLI flags (`--difficulty`, `--min`, `--max`, `--max-attempts`), `play_game(config=None)` loss reveal (`"Out of attempts!"`), and `GameConfig` `bool`/non-`int`/negative `min_val` validation fixes via full ATDD.
- **Explicit post-finish round state** (`MNT-34`): Introduced dedicated `status="round_over"` for post-finish `submit_guess()` calls (both won and lost rounds) via full ATDD.
- **Architecture, ADR & test strategy** (`MNT-25`, `MNT-35`, `MNT-20`, `MNT-16`): Added `docs/architecture.md` documenting pure engine vs. CLI adapter boundaries, validation/state flow, and test seams; promoted `ADR-001` from `Proposed` to `Accepted` and synced with live `MNT-13` / `MNT-34` API; added `docs/test-strategy.md` with the layer guide, `htmlcov/`, manual smoke check, and Section 5 Test Pyramid Guardrail; and added the canonical `Test Target` field to `docs/backlog.md` and `features/acceptance-driven-dev/atdd-loop.md`.
- **CI workflow linting & licensing** (`MNT-29`, `MNT-22`): Added `.github/workflows/actionlint.yml` (`actionlint v1.7.12`, pinned `actions/checkout` SHA, official `ACTIONLINT_SHA256` tarball check before extraction, `contents: read`), added root `LICENSE` (MIT, `Copyright (c) 2026 FarligeFar`), and linked it from `README.md`.

---

## Delivered Items

| ID | PR / Commit | Summary | Group / Labels | Lead |
| :--- | :--- | :--- | :--- | :--- |
| **`MNT-22`** | PR #20 (`b121ed0`) | Added root `LICENSE` (MIT, `Copyright (c) 2026 FarligeFar`) and linked from `README.md`. | Maintenance · `docs`, `tech` | Architect / PO |
| **`MNT-16`** | PR #20 (`b121ed0`) | Added canonical `Test Target` field to `docs/backlog.md` and `features/acceptance-driven-dev/atdd-loop.md`. | Maintenance · `docs`, `devex` | Architect |
| **`MNT-35`** | PR #20 (`b121ed0`) + PR #21 (`7de5eff`) | Promoted `ADR-001` from `Proposed` to `Accepted` and synced with live `MNT-13` / `MNT-34` API. | Maintenance · `docs`, `tech` | Architect |
| **`MNT-20`** | PR #20 (`b121ed0`) + PR #21 (`7de5eff`) | Added `docs/test-strategy.md` (layer guide, `htmlcov/`, manual smoke check, and Section 5 Test Pyramid Guardrail). | Maintenance · `docs`, `test` | QA Tester |
| **`MNT-29`** | PR #20 (`b121ed0`) | Added `.github/workflows/actionlint.yml` (`actionlint v1.7.12`, pinned `actions/checkout` SHA, official `ACTIONLINT_SHA256` tarball check before extraction, `contents: read`). | Maintenance · `ci`, `test`, `security` | QA Tester |
| **`MNT-34`** | PR #20 (`b121ed0`) | Dedicated `status="round_over"` for post-finish `submit_guess()` calls (both won and lost rounds) via full ATDD. | Maintenance · `tech`, `test` | Engineer |
| **`MNT-25`** | PR #21 (`7de5eff`) | Added `docs/architecture.md` documenting pure engine vs. CLI adapter boundaries, validation/state flow, and test seams. | Maintenance · `docs`, `tech` | Architect |
| **`DEV-01`** | PR #21 (`7de5eff`) | Added `DIFFICULTY_PRESETS` (`easy`/`medium`/`hard`), stdlib `argparse` CLI flags (`--difficulty`, `--min`, `--max`, `--max-attempts`), `play_game(config=None)` loss reveal (`"Out of attempts!"`), and `GameConfig` `bool`/non-`int`/negative `min_val` validation fixes via full ATDD. | New Development · `feature`, `test` | Engineer |

> **Note — PR #19 (`95d3380`):** PO backlog refinement (`DEV-02`–`DEV-05` + added `DEV-10`).
> **Note — PR #22 (`6e0fbea`):** Release 3 closeout (`docs/backlog.md` status updates, `docs/release-notes/r3-final.md`, and `P1` R4 refinement items `MNT-36`–`MNT-37`).

---

## Verification & Coverage Summary

- **Unit tests:** **`16/16` passing** (`test_guess.py`, `0.068s` in CI)
- **Acceptance tests:** **`40/40` passing** (`tests/acceptance/`, `2.6s` local)
- **Total tests:** **`56`** (R3 pyramid audit, `n=46` pre-PR #21: `22` unit/static `48%`, `18` integration/tooling `39%`, `6` true game E2E `13%`; `+10` fast unit tests added in PR #21)
- **Measured CI coverage:** **`99%` total** (`277` stmts, `4` miss — passing `--fail-under=90`)
  - `guess.py`: **`98%`**
  - `test_guess.py`: **`99%`**
- **CI checks:** **4/4 green** (`actionlint`, `gitleaks`, `test`, `verify-acceptance`)

---

## Upgrade / Migration Notes

- Default `python guess.py` (no flags) and `guess.play_game()` (0 args) remain 100% backward compatible (`1–100`, unlimited attempts).
