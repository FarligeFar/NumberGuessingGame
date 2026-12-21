# NumberGuessingGame — Product & Engineering Backlog

- **Last Updated:** `2026-12-21`
- **Baseline Commit:** `4f31ca5` (`main`, post-PR #23 / `v1.2.0`)
- **Process Policy:** **ATDD-only — no waivers.** Every item follows the 6-step Acceptance-Driven Development loop in [`features/acceptance-driven-dev/atdd-loop.md`](../features/acceptance-driven-dev/atdd-loop.md) (contract lock → black-box acceptance tests → shortcut audit → red on base → human approval → implementation & verification receipt). For docs-only/process-only items (`MNT-01`, `MNT-02`, `MNT-12`), acceptance criteria are verified as black-box checklist assertions during review. For time-boxed **`spike`** items (`DEV-06`, `DEV-07`, `DEV-08`), the deliverable is a decision doc/ADR under `docs/` verified against explicit exit criteria (no production code merged in the spike PR).

---

## Group & Label Taxonomy

| Dimension | Values & Meaning |
| :--- | :--- |
| **Group** | `Maintenance` (stability, bugs, tests, security, CI, devex, tech debt) · `New Development` (new user-facing capabilities) |
| **Labels** | `feature` (new gameplay/UX) · `bug` (incorrect or fragile behavior) · `tech` (refactoring/architecture/hygiene) · `test` (automated coverage/edge cases) · `security` (secrets, workflow hardening, anti-cheat) · `ci` (GitHub Actions) · `devex` (local tooling/setup) · `docs` (documentation/ADRs) · `ui` (web/graphical interface) · `design` (branding, visual assets) · `spike` (time-boxed research yielding a decision ADR) |
| **Priority** | `P1` (immediate / foundational) · `P2` (next / hardening & quality) · `P3` (planned / roadmap) |
| **Size** | `XS` (< 1 hr, single small change) · `S` (half day, focused PR) · `M` (1–2 days, contract + tests + refactor) |
| **Status** | `Backlog` (captured, unscheduled) · `Ready` (ATDD contract approved) · `In Progress` (active PR) · `Done` (merged to `main`) |

---

## Overview Table

### Maintenance

| ID | Title | Group | Labels | Priority | Size | Status | Lead Role | Proposed By | Dependencies |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `MNT-01` | One-time git history secret & metadata scan | Maintenance | `security`, `tech` | P1 | XS | Done *(PR #5)* | Reviewer | Reviewer | None |
| `MNT-02` | Standardize local Python 3.12 + `coverage` devex docs | Maintenance | `devex`, `docs` | P1 | S | Done *(PR #5)* | Engineer | Engineer | None |
| `MNT-03` | Direct unit tests for `check_guess()` boundary values & exact return strings | Maintenance | `test` | P1 | S | Done *(PR #7)* | QA Tester | QA Tester | None |
| `MNT-04` | Invalid input handling, attempt counter accuracy & Unicode `isdigit()` (`"²"`) bug | Maintenance | `test`, `bug` | P1 | S | Done *(PR #8)* | QA Tester | QA Tester | None |
| `MNT-05` | Harden `acceptance-check.yml` SHA interpolation via `env:` & pin `coverage>=7,<8` | Maintenance | `ci`, `security`, `tech` | P2 | XS | Done *(PR #5)* | Engineer | Reviewer | None |
| `MNT-06` | Add automated secret scanning to PR CI (`gitleaks` or equivalent) | Maintenance | `security`, `ci` | P2 | S | Done *(PR #17)* | Engineer | Reviewer | `MNT-01` |
| `MNT-07` | Enforce CI coverage floor (`--fail-under=90`) in `python-tests.yml` | Maintenance | `ci`, `test` | P2 | XS | Done *(PR #9)* | Engineer | Reviewer, QA Tester | `MNT-03`, `MNT-04`, `MNT-05`, `MNT-09` |
| `MNT-08` | Windows non-UTF-8 emoji safety (`cp1252` `UnicodeEncodeError`) | Maintenance | `bug`, `tech` | P2 | S | Done *(PR #14)* | Engineer | Reviewer | None |
| `MNT-09` | Test replay flow (`yes`, `y`, `no`), normalization & state reset | Maintenance | `test`, `tech` | P2 | S | Done *(PR #7)* | QA Tester | QA Tester | None |
| `MNT-10` | Refactor recursive `play_game()` replay into an iterative loop | Maintenance | `tech`, `bug` | P2 | XS | Done *(PR #15)* | Engineer | Engineer | `MNT-09` |
| `MNT-11` | Validate out-of-range guesses (`1–100`) without penalizing attempts | Maintenance | `bug`, `test` | P2 | S | Done *(PR #16)* | Engineer | QA Tester, Engineer | `MNT-04` |
| `MNT-12` | Lightweight ADR: game-engine API contract & state model | Maintenance | `docs`, `tech` | P2 | XS | Done *(PR #5)* | Architect | Architect | None |
| `MNT-13` | Decouple core game logic from CLI I/O (`input`/`print`/`random`) | Maintenance | `tech`, `test` | P2 | S | Done *(PR #17)* | Engineer | Engineer | `MNT-04`, `MNT-08`, `MNT-10`, `MNT-11`, `MNT-12` |
| `MNT-14` | Rewrite `README.md` to showcase game, AI dev team & ATDD workflow | Maintenance | `docs`, `devex` | P1 | S | Done *(PR #5)* | Engineer | PO | None *(soft overlap: `MNT-02`)* |
| `MNT-15` | Bump GitHub Actions (`checkout`, `setup-python`) to Node.js 24-native majors | Maintenance | `ci`, `tech` | P2 | XS | Done *(PR #17)* | Engineer | PO / Team | `MNT-05` *(serialize w/ `MNT-07`)* |
| `MNT-16` | Add explicit `Test Target` field to backlog card & ATDD Step 0 template | Maintenance | `docs`, `devex` | P2 | XS | Done *(PR #20, b121ed0)* | Architect | Architect + QA Tester | None |
| `MNT-17` | Standardize Reviewer Step 6 handoff packet in `playbooks/pr-checklist.md` | Maintenance | `docs`, `devex` | P3 | XS | Backlog | Reviewer | Reviewer | None |
| `MNT-18` | Document local bootstrap check & Antigravity `define_subagent` flag matrix | Maintenance | `docs`, `devex` | P3 | XS | Backlog | Engineer | Engineer + QA Tester | `MNT-02` |
| `MNT-19` | Add `.github/pull_request_template.md` | Maintenance | `docs`, `devex` | P2 | XS | Done *(PR #13)* | Reviewer | Reviewer | `MNT-17` (soft) |
| `MNT-20` | Add short Test Strategy note (`test_guess.py` vs `tests/acceptance/`, `htmlcov/`, smoke check) | Maintenance | `docs`, `test` | P2 | XS | Done *(PR #20, b121ed0; Test Pyramid Guardrail updated in PR #21, 7de5eff)* | QA Tester | QA Tester | `MNT-16` (soft) |
| `MNT-21` | Add Windows `py -3.12` vs `python` & `cp1252` troubleshooting note | Maintenance | `docs`, `devex` | P2 | XS | Backlog | Engineer | Engineer | None *(revisit after `MNT-08`)* |
| `MNT-22` | Add `LICENSE` file *(required before R3/R4 public distribution)* | Maintenance | `docs`, `tech` | P2 | XS | Done *(PR #20, b121ed0 — MIT, Copyright (c) 2026 FarligeFar)* | Architect / PO | Reviewer | None *(PO chose MIT, Copyright (c) 2026 FarligeFar)* |
| `MNT-23` | Add `SECURITY.md` vulnerability reporting policy *(required before R3/R4 online play)* | Maintenance | `docs`, `security` | P2 | XS | Backlog | Reviewer | Reviewer | `MNT-06` (soft) |
| `MNT-24` | Add `CHANGELOG.md` & `docs/release-process.md` | Maintenance | `docs`, `devex` | P3 | S | Backlog | Engineer | Engineer | None |
| `MNT-25` | Add `docs/architecture.md` | Maintenance | `docs`, `tech` | P3 | S | Done *(PR #21, 7de5eff)* | Architect | Engineer | `MNT-13` |
| `MNT-26` | Add `CONTRIBUTING.md` & updated Player CLI Guide | Maintenance | `docs` | P3 | S | Backlog | Engineer | Reviewer + Engineer | `MNT-04`, `MNT-08`, `MNT-11` |
| `MNT-27` | Unmocked CLI subprocess smoke test | Maintenance | `test`, `ci` | P2 | XS | Done *(PR #13)* | QA Tester | QA Tester | None |
| `MNT-28` | Pin GitHub Actions (`uses:`) to immutable commit SHAs | Maintenance | `security`, `ci` | P2 | XS | Done *(PR #17)* | Reviewer / Engineer | Reviewer | `MNT-15` *(do together or right after Node.js 24 bump)* |
| `MNT-29` | Add `actionlint` workflow validation in CI | Maintenance | `ci`, `test`, `security` | P3 | XS | Done *(PR #20, b121ed0 — actionlint v1.7.12 + SHA-256 verified)* | QA Tester | QA Tester | None *(serialize on workflows)* |
| `MNT-30` | Add wave-entry confidence & file-ownership checklist to `docs/orchestration-guide.md` | Maintenance | `docs`, `devex` | P3 | XS | Backlog | Architect | Architect | None *(complements `MNT-16`)* |
| `MNT-31` | Add stdlib pre-flight environment checker (`scripts/preflight.py`) | Maintenance | `devex`, `tech` | P3 | XS | Backlog | Engineer | Engineer | None |
| `MNT-32` | Add stdlib Markdown relative-link checker + fix `README.md:72-81` prose nit | Maintenance | `docs`, `ci`, `test` | P3 | XS | Backlog | Reviewer | Reviewer | None |
| `MNT-33` | Credit & document `ai-dev-team` origins in `README.md` | Maintenance | `docs` | P2 | XS | Done *(PR #13)* | Engineer | PO | None |
| `MNT-34` | Give `submit_guess()` a dedicated post-finish status | Maintenance | `tech`, `test` | P3 | XS | Done *(PR #20, b121ed0)* | Engineer | Reviewer | `MNT-13` *(soft before `DEV-01`)* |
| `MNT-35` | Promote `ADR-001` from `Proposed` to `Accepted` & sync with final `MNT-13` API | Maintenance | `docs`, `tech` | P3 | XS | Done *(PR #20, b121ed0; 2-line round_over sync in PR #21, 7de5eff)* | Architect | Architect | `MNT-13` |
| `MNT-36` | Scope-based AT runner & reuse-first policy | Maintenance | `ci`, `test`, `docs` | P1 | XS | Backlog | QA Tester | PO / QA Manager | None |
| `MNT-37` | Split `Done` items from `docs/backlog.md` into compact `docs/features.md` with code & test links | Maintenance | `docs`, `devex`, `test` | P1 | S | Backlog | Architect | PO / QA Manager | None *(pair with `MNT-36` & `MNT-32` link checker)* |
| `MNT-38` | Add `requirements-dev.txt` pinning `coverage>=7,<8` for local/CI parity | Maintenance | `devex`, `ci` | P2 | XS | Backlog | Engineer | Engineer + QA Tester | None |
| `MNT-39` | Add Release-Tag Accuracy Gate to `playbooks/pr-checklist.md` | Maintenance | `docs`, `devex` | P2 | XS | Backlog | Reviewer | Reviewer | None |
| `MNT-40` | Add `ADR-002` web/API boundary & shared JSON conformance vectors | Maintenance | `docs`, `test` | P3 | XS | Backlog | Architect | Architect | `MNT-35` *(before `DEV-03` & `DEV-10` diverge)* |
| `MNT-41` | Add `DEV-04` Safety & Moderation Spec (`docs/leaderboard-safety.md`) | Maintenance | `security`, `docs` | P2 | XS | Backlog | Reviewer | Reviewer | None *(before `DEV-04` / `DEV-10` code)* |

### New Development

| ID | Title | Group | Labels | Priority | Size | Status | Lead Role | Proposed By | Dependencies |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `DEV-01` | Configurable difficulty / range & optional max-attempts limit | New Development | `feature`, `test` | P3 | M | Done *(PR #21, 7de5eff — DIFFICULTY_PRESETS, argparse CLI, loss reveal, GameConfig fixes)* | Engineer | Engineer | `MNT-11`, `MNT-12`, `MNT-13` |
| `DEV-02` | Session score & win-streak tracking across replays *(Needs PO Shaping)* | New Development | `feature`, `test` | P3 | S | Backlog | Architect | Architect | `MNT-10`, `MNT-13` |
| `DEV-03` | Web-based UI (play online) *(MVP: Option A — Static HTML/CSS/JS on GitHub Pages; Option B → `DEV-10`)* | New Development | `feature`, `ui` | P3 | M | Backlog | Architect | PO | `MNT-06`, `MNT-12`, `MNT-13` |
| `DEV-04` | Hi-score list (leaderboard) *(Needs PO Shaping)* | New Development | `feature`, `tech`, `test` | P3 | M | Backlog | Engineer | PO | `MNT-06`, `MNT-12`, `MNT-13` |
| `DEV-05` | Game logo & brand asset *(Needs PO Shaping)* | New Development | `design`, `feature` | P3 | S | Backlog | Architect | PO | None |
| `DEV-06` | Spike: Roblox version feasibility *(Needs PO Shaping)* | New Development | `spike`, `tech`, `docs` | P3 | S | Backlog | Architect | PO | `MNT-12` (recommended) |
| `DEV-07` | Spike: Multiplayer version feasibility *(Needs PO Shaping)* | New Development | `spike`, `tech`, `security`, `docs` | P3 | S | Backlog | Architect | PO | `MNT-06`, `MNT-12` |
| `DEV-08` | Spike: Android app version feasibility *(Needs PO Shaping)* | New Development | `spike`, `tech`, `docs` | P3 | S | Backlog | Architect | PO | `MNT-12` (recommended) |
| `DEV-09` | Package original version as standalone PC executable *(Needs PO Shaping)* | New Development | `feature`, `tech`, `devex` | P3 | M | Backlog | Engineer | PO | `MNT-08`, `MNT-10` |
| `DEV-10` | Server-backed Web UI & shared online leaderboard *(Option B — future follow-up to `DEV-03`)* | New Development | `feature`, `ui`, `security`, `tech` | P3 | M | Backlog *(Needs PO Shaping)* | Architect / Engineer | PO | `MNT-22`, `MNT-23`, `DEV-03`, `DEV-04` |

---

## Maintenance Backlog

### `MNT-01` — One-time git history secret & metadata scan
- **ID:** `MNT-01` | **Group:** `Maintenance` | **Labels:** `security`, `tech`
- **Priority:** `P1` | **Size:** `XS` | **Status:** `Done` *(PR #5 — `release-1/wave-1` `fed119f`)*
- **Proposed By:** `Reviewer` | **Lead Role:** `Reviewer`
- **Dependencies:** None | **CODEOWNERS:** No

**Why It Matters (Evidence):**
Before adding automated CI secret scanning (`MNT-06`), the existing git history (including pre-PR #3 commits that previously tracked `.coverage` and `__pycache__/*.pyc`) should be audited once for leaked credentials, tokens, local paths, or PII.

**Draft ATDD Acceptance Criteria:**
- **Given** the full git history up to `main`, **when** the history scan runs using an approved read-only scanner (or git log/object audit), **then** a summary report records scanner/command, exit code, and 0 unaddressed secrets (or escalates findings for rotation without editing history unilaterally).

---

### `MNT-02` — Standardize local Python 3.12 + `coverage` devex docs
- **ID:** `MNT-02` | **Group:** `Maintenance` | **Labels:** `devex`, `docs`
- **Priority:** `P1` | **Size:** `S` | **Status:** `Done` *(PR #5 — `release-1/wave-1` `fed119f`)*
- **Proposed By:** `Engineer` | **Lead Role:** `Engineer`
- **Dependencies:** None | **CODEOWNERS:** No

- **Why It Matters (Evidence):**
`AGENTS.md` notes that `coverage` is not installed in the local bootstrap environment, so contributors hit a mismatch with `.github/workflows/python-tests.yml` (lines 23–29). Adding concise local setup docs (Python 3.12, optional `.venv`, `coverage` install/run commands) aligns local and CI verification. *(Soft dependency: align the documented local `coverage` pin with `MNT-05` — `coverage>=7,<8`. Soft overlap: coordinate with `MNT-14` so both reference/update the same `README.md` setup section without colliding in parallel. Note: CI `htmlcov/` upload is already completed in PR #3.)*

**Draft ATDD Acceptance Criteria:**
- **Given** a fresh clone with Python 3.12, **when** a contributor follows the setup steps documented in `README.md` (or `docs/`), **then** creating an optional `.venv`, installing `coverage`, and running `coverage run -m unittest discover -v` succeeds cleanly without modifying tracked repo files.

---

### `MNT-03` — Direct unit tests for `check_guess()` boundary values & exact return strings
- **ID:** `MNT-03` | **Group:** `Maintenance` | **Labels:** `test`
- **Priority:** `P1` | **Size:** `S` | **Status:** `Done` *(PR #7 — `ec2fd7f`, merged `fe9133d`)*
- **Proposed By:** `QA Tester` | **Lead Role:** `QA Tester`
- **Dependencies:** None | **CODEOWNERS:** Yes if placed under `/tests/acceptance/`

**Why It Matters (Evidence):**
`test_guess.py` (lines 10–18) only exercises `play_game()` with substring checks (`"Too low!" in text`, ignoring emojis). `check_guess(secret_number, guess)` (`guess.py:3-9`) has no direct unit tests for boundary comparisons (`secret - 1`, `secret`, `secret + 1`) or exact return strings (`"🔻 Too low!"`, `"🔺 Too high!"`, `"Correct!"`).

**Draft ATDD Acceptance Criteria:**
- **Given** `check_guess(secret_number, guess)`, **when** called with `guess < secret_number` (including `1` vs `2` and `99` vs `100`), `guess > secret_number`, and `guess == secret_number`, **then** it returns the exact expected string for each case without mutating global state.
- **Shortcut audit:** Verify off-by-one boundary (`secret - 1` and `secret + 1`), not just wide gaps like `25`/`75` vs `50`.

---

### `MNT-04` — Invalid input handling, attempt counter accuracy & Unicode `isdigit()` (`"²"`) bug
- **ID:** `MNT-04` | **Group:** `Maintenance` | **Labels:** `test`, `bug`
- **Priority:** `P1` | **Size:** `S` | **Status:** `Done` *(PR #8 — `aa0895c`, merged `60ad2c7`)*
- **Proposed By:** `QA Tester` | **Lead Role:** `QA Tester`
- **Dependencies:** None | **CODEOWNERS:** Yes (`/tests/acceptance/`)

**Why It Matters (Evidence):**
`guess.py:22-26` checks `guess_input.isdigit()` before calling `int(guess_input)`. In Python, `"²".isdigit()` (and other Unicode superscript/non-ASCII digits) returns `True`, causing `int("²")` at line 26 to raise an unhandled `ValueError`. In addition, `test_guess.py` has zero coverage for invalid inputs (`""`, `"abc"`, `"-5"`, `"3.14"`) or verifying that rejected inputs do not increment `attempts` (`guess.py:27`).

**Draft ATDD Acceptance Criteria:**
- **Given** a running game with secret `50`, **when** the player enters invalid values (`""`, `"abc"`, `"-5"`, `"3.14"`, `"²"`), **then** the game does not crash, prompts for a valid number, does **not** increment `attempts`, and **when** the player then enters `"50"`, reports completion in `1` attempt.
- **Shortcut audit:** Include Unicode superscript `"²"` and whitespace-only `"   "` so `str.isdigit()` alone fails on base commit.

---

### `MNT-05` — Harden `acceptance-check.yml` SHA interpolation via `env:` & pin `coverage>=7,<8`
- **ID:** `MNT-05` | **Group:** `Maintenance` | **Labels:** `ci`, `security`, `tech`
- **Priority:** `P2` | **Size:** `XS` | **Status:** `Done` *(PR #5 — `release-1/wave-1` `fed119f`)*
- **Proposed By:** `Reviewer` | **Lead Role:** `Engineer`
- **Dependencies:** None | **CODEOWNERS:** Yes (`/.github/workflows/`)

**Why It Matters (Evidence):**
`.github/workflows/acceptance-check.yml` (lines 34–35) interpolates `${{ github.event.pull_request.base.sha }}` and `${{ github.event.pull_request.head.sha }}` directly inside a bash `run:` block instead of passing them through `env:`. `.github/workflows/python-tests.yml` (line 23) installs unpinned `coverage`, risking surprise major-version breaks.

**Draft ATDD Acceptance Criteria:**
- **Given** `.github/workflows/acceptance-check.yml`, **when** inspecting the `diff` step, **then** all `${{ github.event... }}` expressions are bound via `env:` and referenced as quoted shell variables (`"$BASE_SHA"`, `"$PR_SHA"`).
- **Given** `.github/workflows/python-tests.yml`, **when** installing dependencies, **then** `coverage` is constrained to `coverage>=7,<8` and CI passes on PR.

---

### `MNT-06` — Add automated secret scanning to PR CI (`gitleaks` or equivalent)
- **ID:** `MNT-06` | **Group:** `Maintenance` | **Labels:** `security`, `ci`
- **Priority:** `P2` | **Size:** `S` | **Status:** `Done` *(PR #17, merged `6f750fd`)*
- **Proposed By:** `Reviewer` | **Lead Role:** `Engineer`
- **Dependencies:** `MNT-01` | **CODEOWNERS:** Yes (`/.github/workflows/`)

**Why It Matters (Evidence):**
Currently no PR check prevents accidental commits of secrets, tokens, or `.env` files. Adding a lightweight, read-only secret-scanning workflow enforces defense-in-depth beyond prompt-level guardrails in `AGENTS.md`.

**Draft ATDD Acceptance Criteria:**
- **Given** a pull request against `main`, **when** the secret-scanning CI job runs with `permissions: contents: read`, **then** it scans PR commits using a pinned action version/SHA, passes cleanly on the repo baseline, and fails if a test secret pattern is introduced in a non-merged verification branch.

---

### `MNT-07` — Enforce CI coverage floor (`--fail-under=90`) in `python-tests.yml`
- **ID:** `MNT-07` | **Group:** `Maintenance` | **Labels:** `ci`, `test`
- **Priority:** `P2` | **Size:** `XS` | **Status:** `Done` *(PR #9 — `75b28a4`, merged `fcfd3ee`, `--fail-under=90`)*
- **Proposed By:** `Reviewer`, `QA Tester` | **Lead Role:** `Engineer`
- **Dependencies:** `MNT-03`, `MNT-04`, `MNT-05`, `MNT-09` *(serialize after `MNT-05` on `python-tests.yml`, and after `MNT-03`/`MNT-04`/`MNT-09` so the floor includes replay lines)* | **CODEOWNERS:** Yes (`/.github/workflows/`)

**Why It Matters (Evidence):**
`.github/workflows/python-tests.yml` (line 28) runs `coverage report -m` without `--fail-under=<N>`, so coverage regressions pass CI silently. *(Deduped Reviewer #4 + QA #5; `coverage html` and artifact upload are already done in PR #3.)*

**Draft ATDD Acceptance Criteria:**
- **Given** the PR test suite passes after `MNT-03` and `MNT-04`, **when** `coverage report -m --fail-under=<N>` runs in CI (recommended initial floor: `85` or baseline minus small buffer, confirmed by PO), **then** CI exits `0` at or above `<N>%` and fails non-zero if coverage drops below `<N>%`.

---

### `MNT-08` — Windows non-UTF-8 emoji safety (`cp1252` `UnicodeEncodeError`)
- **ID:** `MNT-08` | **Group:** `Maintenance` | **Labels:** `bug`, `tech`
- **Priority:** `P2` | **Size:** `S` | **Status:** `Done` *(PR #14, merged `27c798c`)*
- **Proposed By:** `Reviewer` | **Lead Role:** `Engineer`
- **Dependencies:** None | **CODEOWNERS:** Yes if acceptance tests are added under `/tests/acceptance/`

**Why It Matters (Evidence):**
`guess.py` emits non-ASCII emojis on lines 5, 7, 12, 23, 30, 37, and 39 (`🔻`, `🔺`, `🎯`, `❌`, `✅`, `🔁`, `👋`). On Windows consoles or piped stdout configured with `cp1252` (default on many Windows PowerShell 5.1 setups), `print()` raises `UnicodeEncodeError` and crashes the game.

- **Draft ATDD Acceptance Criteria:**
- **Given** a subprocess running `python guess.py` with `PYTHONIOENCODING=cp1252`, **when** the player makes a low guess, high guess, invalid guess, winning guess, replays, and exits, **then** the process completes every outcome with exit code `0` and no `UnicodeEncodeError`.
- **Constraint:** The encoding fix **MUST** stay at the CLI **stdout boundary** (e.g., stream encoding/fallback at output time). Do **NOT** strip emojis from `check_guess()` return values locked by `MNT-03`.
- **Shortcut audit:** Verify the actual subprocess stdout encoding is `cp1252` (do not silently ignore only the welcome banner while leaving `Too low!`/`Too high!` crashing).

---

### `MNT-09` — Test replay flow (`yes`, `y`, `no`), normalization & state reset
- **ID:** `MNT-09` | **Group:** `Maintenance` | **Labels:** `test`, `tech`
- **Priority:** `P2` | **Size:** `S` | **Status:** `Done` *(PR #7 — `ec2fd7f`, merged `fe9133d`)*
- **Proposed By:** `QA Tester` | **Lead Role:** `QA Tester`
- **Dependencies:** None | **CODEOWNERS:** Yes (`/tests/acceptance/`)

**Why It Matters (Evidence):**
`test_guess.py` only tests `'no'` on replay (`line 8`). The replay normalization (`strip().lower()` at `guess.py:35`), `'yes'`/`'y'` acceptance (`guess.py:36`), attempt counter reset, and new secret selection are untested.

**Draft ATDD Acceptance Criteria:**
- **Given** a completed round, **when** the player answers `"  YES  "`, `"y"`, or `"no"`, **then** `"  YES  "` and `"y"` start a new round with `attempts` reset to `0` and a newly drawn `secret_number`, while `"no"` (or any unrecognized replay answer, e.g., `"maybe"`) prints the exit message and terminates.

---

### `MNT-10` — Refactor recursive `play_game()` replay into an iterative loop
- **ID:** `MNT-10` | **Group:** `Maintenance` | **Labels:** `tech`, `bug`
- **Priority:** `P2` | **Size:** `XS` | **Status:** `Done` *(PR #15, merged `2879560`)*
- **Proposed By:** `Engineer` | **Lead Role:** `Engineer`
- **Dependencies:** `MNT-09` | **CODEOWNERS:** Yes (if adding tests under `/tests/acceptance/`)

**Why It Matters (Evidence):**
`guess.py:35-38` calls `play_game()` recursively when `play_again in ['yes', 'y']`. Playing enough consecutive rounds exceeds Python's recursion limit (`RecursionError`). Replacing recursion with an iterative loop preserves behavior with `O(1)` stack depth.

**Draft ATDD Acceptance Criteria:**
- **Given** a player replays consecutively for `1,100` rounds (exceeding default `sys.getrecursionlimit()` of `1000`), **when** the player finishes and enters `"no"`, **then** all rounds complete with reset attempt counters and no `RecursionError`, and all locked `MNT-09` replay tests remain green.

---

### `MNT-11` — Validate out-of-range guesses (`1–100`) without penalizing attempts
- **ID:** `MNT-11` | **Group:** `Maintenance` | **Labels:** `bug`, `test`
- **Priority:** `P2` | **Size:** `S` | **Status:** `Done` *(PR #16, merged `6b73037`)*
- **Proposed By:** `QA Tester`, `Engineer` | **Lead Role:** `Engineer`
- **Dependencies:** `MNT-04` | **CODEOWNERS:** Yes (`/tests/acceptance/`)

**Why It Matters (Evidence):**
`guess.py:13` tells the player `"I'm thinking of a number between 1 and 100."`, yet `guess.py:26-29` accepts `0`, `101`, or `9999`, increments `attempts`, and prints `"Too low!"`/`"Too high!"`. *(Deduped QA #4 + Engineer #3. Confirmed PO framing: `Maintenance` / `bug` because it contradicts the existing prompt.)*

**Draft ATDD Acceptance Criteria:**
- **Given** a secret of `50` and range `1–100`, **when** the player enters `0` or `101`, **then** the game warns that the guess must be between `1` and `100` and does **not** increment `attempts`.
- **Given** the same game, **when** the player enters boundary values `1` and `100`, **then** both are accepted as valid guesses and increment `attempts` normally.

---

### `MNT-12` — Lightweight ADR: game-engine API contract & state model
- **ID:** `MNT-12` | **Group:** `Maintenance` | **Labels:** `docs`, `tech`
- **Priority:** `P2` | **Size:** `XS` | **Status:** `Done` *(PR #5 — `release-1/wave-1` `fed119f`)*
- **Proposed By:** `Architect` | **Lead Role:** `Architect`
- **Dependencies:** None | **CODEOWNERS:** No

**Why It Matters (Evidence):**
Per ATDD Step 0 (`features/acceptance-driven-dev/atdd-loop.md`), decoupling (`MNT-13`) and configurable difficulty (`DEV-01`) need a minimal, locked public contract first: module path, pure function signatures, error/validation types, and RNG injection strategy.

**Draft ATDD Acceptance Criteria:**
- **Given** `docs/adr/001-game-engine-contract.md` (or agreed location under `docs/`), **when** reviewed by `Engineer` and `QA Tester`, **then** it defines public function signatures, validation outcomes (invalid vs. out-of-range vs. low/high/correct), backward compatibility for `guess.check_guess` / `guess.play_game`, and how RNG/I/O are injected for deterministic tests.

---

### `MNT-13` — Decouple core game logic from CLI I/O (`input`/`print`/`random`)
- **ID:** `MNT-13` | **Group:** `Maintenance` | **Labels:** `tech`, `test`
- **Priority:** `P2` | **Size:** `S` | **Status:** `Done` *(PR #17, merged `6f750fd`)*
- **Proposed By:** `Engineer` | **Lead Role:** `Engineer`
- **Dependencies:** `MNT-04`, `MNT-08`, `MNT-10`, `MNT-11`, `MNT-12` *(completing prior `guess.py` fixes avoids repeated edits/rework)* | **CODEOWNERS:** Yes (if adding tests under `/tests/acceptance/`)

**Why It Matters (Evidence):**
Currently `play_game()` (`guess.py:11-40`) interleaves `random.randint`, `input`, `print`, validation, and control flow in one function, forcing tests to monkeypatch `builtins.input`, `builtins.print`, and `random.randint`. Separating pure logic from CLI I/O unlocks clean tests and makes `DEV-01`/`DEV-02` straightforward.

**Draft ATDD Acceptance Criteria:**
- **Given** the contract locked in `MNT-12`, **when** core guessing/validation/round logic is invoked directly in acceptance tests without patching `builtins.input` or `builtins.print`, **then** all outcomes behave identically to the CLI entrypoint (`python guess.py`), and all pre-existing acceptance tests pass unchanged.

---

### `MNT-14` — Rewrite `README.md` to showcase the game, AI dev team & ATDD workflow
- **ID:** `MNT-14` | **Group:** `Maintenance` | **Labels:** `docs`, `devex`
- **Priority:** `P1` | **Size:** `S` | **Status:** `Done` *(PR #5 — `release-1/wave-1` `fed119f`)*
- **Proposed By:** `PO` | **Lead Role:** `Engineer` *(with `Architect` & `Reviewer` input)*
- **Dependencies:** None *(soft overlap: `MNT-02` — coordinate on the local Python `3.12` + `coverage` setup section so Wave 1 edits do not collide)* | **CODEOWNERS:** No

**Why It Matters (Evidence):**
`README.md` (lines 1–5) is currently 5 bare lines describing only the original script and initial UT/CI setup. It does not reflect how to play, how CI and ATDD acceptance checks actually work (`python-tests.yml`, `acceptance-check.yml`), or the repository's AI Dev Team collaboration setup (`AGENTS.md`, `roles/`, `.agents/`, `docs/backlog.md`).

**Draft ATDD Acceptance Criteria:**
- **Given** the rewritten `README.md` is reviewed as a front-door entry point, **when** checked against repository contents, **then** it covers:
  1. **The game:** concise overview, Python `3.12` stdlib requirements, and how to play (`python guess.py`).
  2. **Testing & CI:** `unittest` + `coverage`, `.github/workflows/python-tests.yml`, `.github/workflows/acceptance-check.yml`, and the ATDD red-on-base / green-on-PR check.
  3. **AI Dev Team setup:** `AGENTS.md`, `roles/`, `.agents/`, collaborative peer workflow, and the **ATDD-only policy (no waivers)**.
  4. **Navigation:** clean links to `AGENTS.md`, `docs/backlog.md`, `docs/orchestration-guide.md`, `docs/quota-tips.md`, and `features/acceptance-driven-dev/`.
- **Verification check:** Every relative Markdown link in `README.md` resolves to an existing file in the repo, and local setup instructions stay aligned with `MNT-02` / `MNT-05` (`coverage>=7,<8`).

---

### `MNT-15` — Bump GitHub Actions (`checkout`, `setup-python`) to Node.js 24-native majors
- **ID:** `MNT-15` | **Group:** `Maintenance` | **Labels:** `ci`, `tech`
- **Priority:** `P2` | **Size:** `XS` | **Status:** `Done` *(PR #17, merged `6f750fd`)*
- **Proposed By:** `PO / Team` | **Lead Role:** `Engineer`
- **Dependencies:** `MNT-05` *(serialize with `MNT-07` on `.github/workflows/`)* | **CODEOWNERS:** Yes (`/.github/workflows/`)

**Why It Matters (Evidence):**
PR #5 (`release-1/wave-1`, `fed119f`) surfaced a non-blocking GitHub Actions **Node.js 20 deprecation warning** for `actions/checkout` and `actions/setup-python`. Upgrading to Node.js 24-native major versions avoids future runner breakage when GitHub removes Node.js 20.

**Draft ATDD Acceptance Criteria:**
- **Given** `.github/workflows/python-tests.yml` and `.github/workflows/acceptance-check.yml`, **when** `actions/checkout` and `actions/setup-python` (and `actions/upload-artifact` if affected) are bumped to Node.js 24-native majors, **then** both workflows run green with zero Node.js 20 deprecation warnings.

---

### `MNT-16` — Add explicit `Test Target` field to backlog card & ATDD Step 0 template
- **ID:** `MNT-16` | **Group:** `Maintenance` | **Labels:** `docs`, `devex`
- **Priority:** `P2` | **Size:** `XS` | **Status:** `Done` *(PR #20, b121ed0)*
- **Proposed By:** `Architect + QA Tester` | **Lead Role:** `Architect`
- **Dependencies:** None | **CODEOWNERS:** No

**Why It Matters (Evidence):**
Wave 1 retrospective highlighted that distinguishing between red-on-base acceptance tests (`tests/acceptance/`), characterization unit tests (`test_*.py`), and doc/spike checklists upfront avoids wasted test rework under `acceptance-check.yml`.

**Draft ATDD Acceptance Criteria:**
- **Given** the backlog card template (`docs/backlog.md`) and ATDD Step 0 (`features/acceptance-driven-dev/atdd-loop.md`), **when** reviewed by `Architect` and `QA Tester`, **then** both include an explicit `Test Target` field (`tests/acceptance/` red-on-base | `test_*.py` characterization | `doc/spike checklist`).

---

### `MNT-17` — Standardize Reviewer Step 6 handoff packet in `playbooks/pr-checklist.md`
- **ID:** `MNT-17` | **Group:** `Maintenance` | **Labels:** `docs`, `devex`
- **Priority:** `P3` | **Size:** `XS` | **Status:** `Backlog`
- **Proposed By:** `Reviewer` | **Lead Role:** `Reviewer`
- **Dependencies:** None | **CODEOWNERS:** No

**Why It Matters (Evidence):**
PR #5 retrospective noted that Reviewer Step 6 checks are faster and more reliable when the handoff packet consistently includes `git status`, `git diff`, and the exact list of new/modified `tests/acceptance/` paths.

**Draft ATDD Acceptance Criteria:**
- **Given** `playbooks/pr-checklist.md`, **when** reviewed by `Reviewer`, **then** Step 6 includes a compact checklist specifying `git status`, `git diff`, and exact new/modified `tests/acceptance/` paths.

---

### `MNT-18` — Document local bootstrap check & Antigravity `define_subagent` flag matrix
- **ID:** `MNT-18` | **Group:** `Maintenance` | **Labels:** `docs`, `devex`
- **Priority:** `P3` | **Size:** `XS` | **Status:** `Backlog`
- **Proposed By:** `Engineer + QA Tester` | **Lead Role:** `Engineer`
- **Dependencies:** `MNT-02` | **CODEOWNERS:** No

**Why It Matters (Evidence):**
Retrospective noted avoidable `UNVERIFIED` subagent round-trips caused by missing local bootstrap checks and unclear `define_subagent` tool-flag expectations in Antigravity sessions.

**Draft ATDD Acceptance Criteria:**
- **Given** the documented bootstrap check and `define_subagent` flag matrix (in `docs/orchestration-guide.md` or linked devex guide), **when** a new session checks prerequisites before invoking subagents, **then** roles know which flags/commands enable test execution and verification without extra round-trips.

---

### `MNT-19` — Add `.github/pull_request_template.md`
- **ID:** `MNT-19` | **Group:** `Maintenance` | **Labels:** `docs`, `devex`
- **Priority:** `P2` | **Size:** `XS` | **Status:** `Done` *(PR #13, merged `a4eb329`)*
- **Proposed By:** `Reviewer` | **Lead Role:** `Reviewer`
- **Dependencies:** `MNT-17` (soft) | **CODEOWNERS:** No

**Why It Matters (Evidence):**
The repo has no PR template, so PR descriptions vary in whether they include ATDD receipts, `Test Target`, `git status`/`git diff` verification, and `CODEOWNERS` notes.

**Draft ATDD Acceptance Criteria:**
- **Given** `.github/pull_request_template.md`, **when** a contributor opens a PR, **then** the template prompts for Summary, Changed Files, Test Target (`tests/acceptance/` red-on-base | `test_*.py` characterization | `doc/spike checklist`), ATDD Receipt / Verification commands, and Risks & Open Questions, aligning with `MNT-17`.

---

### `MNT-20` — Add short Test Strategy note
- **ID:** `MNT-20` | **Group:** `Maintenance` | **Labels:** `docs`, `test`
- **Priority:** `P2` | **Size:** `XS` | **Status:** `Done` *(PR #20, b121ed0; Test Pyramid Guardrail updated in PR #21, 7de5eff)*
- **Proposed By:** `QA Tester` | **Lead Role:** `QA Tester`
- **Dependencies:** `MNT-16` (soft) | **CODEOWNERS:** No

**Why It Matters (Evidence):**
Contributors need a concise guide explaining when to add characterization unit tests in `test_guess.py` versus red-on-base acceptance tests in `tests/acceptance/`, how to inspect `htmlcov/`, and a quick manual smoke check.

**Draft ATDD Acceptance Criteria:**
- **Given** the Test Strategy note (under `docs/` or linked from `README.md`), **when** reviewed by `QA Tester`, **then** it clearly distinguishes `test_guess.py` vs. `tests/acceptance/`, explains how to download/open `htmlcov/` from CI or local runs, and includes a 4-bullet manual smoke check.

---

### `MNT-21` — Add Windows `py -3.12` vs `python` & `cp1252` troubleshooting note
- **ID:** `MNT-21` | **Group:** `Maintenance` | **Labels:** `docs`, `devex`
- **Priority:** `P2` | **Size:** `XS` | **Status:** `Backlog`
- **Proposed By:** `Engineer` | **Lead Role:** `Engineer`
- **Dependencies:** None *(revisit after `MNT-08`)* | **CODEOWNERS:** No

**Why It Matters (Evidence):**
On Windows PowerShell 5.1, `python` may resolve to the wrong interpreter or Store alias instead of `py -3.12`, and non-UTF-8 `cp1252` consoles hit emoji encoding issues prior to `MNT-08`.

**Draft ATDD Acceptance Criteria:**
- **Given** the Windows troubleshooting note, **when** a contributor hits interpreter mismatch or `UnicodeEncodeError`, **then** it documents `py -3.12` vs. `python` verification, `PYTHONIOENCODING=utf-8` workaround, and notes to revisit/simplify after `MNT-08` lands.

---

### `MNT-22` — Add `LICENSE` file *(required before R3/R4 public distribution)*
- **ID:** `MNT-22` | **Group:** `Maintenance` | **Labels:** `docs`, `tech`
- **Priority:** `P2` | **Size:** `XS` | **Status:** `Done` *(PR #20, b121ed0 — MIT, Copyright (c) 2026 FarligeFar)*
- **Proposed By:** `Reviewer` | **Lead Role:** `Architect` / `PO`
- **Dependencies:** None *(PO chose MIT, Copyright (c) 2026 FarligeFar)* | **CODEOWNERS:** No

**Why It Matters (Evidence):**
Without a `LICENSE` file, public distribution of the game, brand assets (`DEV-05`), web UI (`DEV-03`), or standalone PC executable (`DEV-09`) defaults to ambiguous copyright terms. **PO Decision:** **MIT License**, `Copyright (c) 2026 FarligeFar`. Required `LICENSE` file in repo root.

**Draft ATDD Acceptance Criteria:**
- **Given** the PO decision for the **MIT License** (`Copyright (c) 2026 FarligeFar`), **when** `LICENSE` is added at the repo root, **then** it contains the exact standard MIT License text with `Copyright (c) 2026 FarligeFar`, and `README.md` links to it cleanly.

---

### `MNT-23` — Add `SECURITY.md` vulnerability reporting policy *(required before R3/R4 online play)*
- **ID:** `MNT-23` | **Group:** `Maintenance` | **Labels:** `docs`, `security`
- **Priority:** `P2` | **Size:** `XS` | **Status:** `Backlog`
- **Proposed By:** `Reviewer` | **Lead Role:** `Reviewer`
- **Dependencies:** `MNT-06` (soft) | **CODEOWNERS:** No

**Why It Matters (Evidence):**
Before launching public web play (`DEV-03`), persistent leaderboards (`DEV-04`), or multiplayer (`DEV-07`), the repo needs a clear, responsible vulnerability disclosure path.

**Draft ATDD Acceptance Criteria:**
- **Given** `SECURITY.md` at the repo root, **when** reviewed by `Reviewer` and PO, **then** it defines supported versions, how to report vulnerabilities privately (no public issues for secrets/exploits), and expected triage response timeline.

---

### `MNT-24` — Add `CHANGELOG.md` & `docs/release-process.md`
- **ID:** `MNT-24` | **Group:** `Maintenance` | **Labels:** `docs`, `devex`
- **Priority:** `P3` | **Size:** `S` | **Status:** `Backlog`
- **Proposed By:** `Engineer` | **Lead Role:** `Engineer`
- **Dependencies:** None | **CODEOWNERS:** No

**Why It Matters (Evidence):**
Release notes currently live under `docs/release-notes/` (starting with `r1-wave-1.md`), but there is no single chronological `CHANGELOG.md` or documented release-cutting checklist.

**Draft ATDD Acceptance Criteria:**
- **Given** `CHANGELOG.md` (Keep a Changelog style) and `docs/release-process.md`, **when** reviewed, **then** `CHANGELOG.md` records shipped PRs/releases accurately without unrefined future promises, and `docs/release-process.md` documents release slicing, tagging, and release-note publication steps.

---

### `MNT-25` — Add `docs/architecture.md`
- **ID:** `MNT-25` | **Group:** `Maintenance` | **Labels:** `docs`, `tech`
- **Priority:** `P3` | **Size:** `S` | **Status:** `Done` *(PR #21, 7de5eff)*
- **Proposed By:** `Engineer` | **Lead Role:** `Architect`
- **Dependencies:** `MNT-13` | **CODEOWNERS:** No

**Why It Matters (Evidence):**
Documenting the full runtime architecture before `MNT-13` decouples `guess.py` would create immediate drift. Writing it right after `MNT-13` captures the real module boundaries for R3/R4 contributors.

**Draft ATDD Acceptance Criteria:**
- **Given** `MNT-13` has merged, **when** `docs/architecture.md` is added, **then** it accurately describes core engine vs. CLI adapter boundaries, validation/state flow, test seams, and links to the `MNT-12` ADR.

---

### `MNT-26` — Add `CONTRIBUTING.md` & updated Player CLI Guide
- **ID:** `MNT-26` | **Group:** `Maintenance` | **Labels:** `docs`
- **Priority:** `P3` | **Size:** `S` | **Status:** `Backlog`
- **Proposed By:** `Reviewer + Engineer` | **Lead Role:** `Engineer`
- **Dependencies:** `MNT-04`, `MNT-08`, `MNT-11` | **CODEOWNERS:** No

**Why It Matters (Evidence):**
Updating the Player CLI Guide before `MNT-04` (invalid input), `MNT-08` (Windows `cp1252`), and `MNT-11` (`1–100` validation) land would immediately go stale. Consolidating contributor onboarding in `CONTRIBUTING.md` alongside finalized CLI behavior keeps docs accurate.

**Draft ATDD Acceptance Criteria:**
- **Given** `MNT-04`, `MNT-08`, and `MNT-11` have merged, **when** `CONTRIBUTING.md` and the Player CLI Guide are published, **then** all documented inputs, error messages, boundaries, and contribution/ATDD steps match actual CLI behavior and resolve all relative links.

---

### `MNT-27` — Unmocked CLI subprocess smoke test
- **ID:** `MNT-27` | **Group:** `Maintenance` | **Labels:** `test`, `ci`
- **Priority:** `P2` | **Size:** `XS` | **Status:** `Done` *(PR #13, merged `a4eb329`)*
- **Proposed By:** `QA Tester` | **Lead Role:** `QA Tester`
- **Dependencies:** None | **CODEOWNERS:** No *(Yes if placed under `/tests/acceptance/`)*

**Why It Matters (Evidence):**
Current tests mock `builtins.input`, `builtins.print`, and `random.randint`, which skips `if __name__ == "__main__":` and real `stdin`/`stdout` behavior. A minimal subprocess smoke test verifies the real CLI entrypoint end-to-end.

**Draft ATDD Acceptance Criteria:**
- **Given** a subprocess running `python guess.py` via `subprocess.run`, **when** valid guesses and a replay/exit response are piped to real `stdin` (without mocking `input`/`print`), **then** the process exercises `if __name__ == "__main__":`, emits expected prompts/outcome to real `stdout`, and exits with code `0`.

---

### `MNT-28` — Pin GitHub Actions (`uses:`) to immutable commit SHAs
- **ID:** `MNT-28` | **Group:** `Maintenance` | **Labels:** `security`, `ci`
- **Priority:** `P2` | **Size:** `XS` | **Status:** `Done` *(PR #17, merged `6f750fd`)*
- **Proposed By:** `Reviewer` | **Lead Role:** `Reviewer` / `Engineer`
- **Dependencies:** `MNT-15` *(do together or right after Node.js 24 bump)* | **CODEOWNERS:** Yes (`/.github/workflows/`)

**Why It Matters (Evidence):**
Workflows currently reference mutable version tags (e.g., `@v4`), leaving CI exposed if an upstream tag is silently retargeted. Pinning `uses:` references to immutable commit SHAs (with version comments) hardens supply-chain integrity.

**Draft ATDD Acceptance Criteria:**
- **Given** all workflow files under `.github/workflows/`, **when** inspected after pinning, **then** every external `uses:` action references a full 40-character commit SHA with an inline version comment (e.g., `# v4.x.x`), and CI passes green on PR.

---

### `MNT-29` — Add `actionlint` workflow validation in CI
- **ID:** `MNT-29` | **Group:** `Maintenance` | **Labels:** `ci`, `test`, `security`
- **Priority:** `P3` | **Size:** `XS` | **Status:** `Done` *(PR #20, b121ed0 — actionlint v1.7.12 + SHA-256 verified)*
- **Proposed By:** `QA Tester` | **Lead Role:** `QA Tester`
- **Dependencies:** None *(serialize on workflows)* | **CODEOWNERS:** Yes (`/.github/workflows/`)

**Why It Matters (Evidence):**
Syntax, expression, and shellcheck mistakes inside `.github/workflows/*.yml` currently aren't caught until a PR triggers the workflow or someone writes brittle raw-text YAML assertions. Running `actionlint` in CI validates workflow structure automatically.

**Draft ATDD Acceptance Criteria:**
- **Given** a PR touching `.github/workflows/`, **when** the `actionlint` CI check runs with `permissions: contents: read`, **then** it passes cleanly on valid workflows and fails non-zero if a workflow syntax/expression error is introduced.

---

### `MNT-30` — Add wave-entry confidence & file-ownership checklist to `docs/orchestration-guide.md`
- **ID:** `MNT-30` | **Group:** `Maintenance` | **Labels:** `docs`, `devex`
- **Priority:** `P3` | **Size:** `XS` | **Status:** `Backlog`
- **Proposed By:** `Architect` | **Lead Role:** `Architect`
- **Dependencies:** None *(complements `MNT-16`)* | **CODEOWNERS:** No

**Why It Matters (Evidence):**
Release 1 retrospective surfaced parallel same-file collisions (`README.md`, `python-tests.yml`) and late contract surprises. A compact wave-entry checklist in `docs/orchestration-guide.md` confirms file ownership, dependencies, and `Test Target` tags before parallel work starts.

**Draft ATDD Acceptance Criteria:**
- **Given** `docs/orchestration-guide.md`, **when** reviewed by `Architect` and `QA Tester`, **then** it includes a concise wave-entry confidence & file-ownership checklist covering: no parallel writes to the same file, `CODEOWNERS` paths flagged, `Test Target` tagged (`MNT-16`), and deferred edge cases noted.

---

### `MNT-31` — Add stdlib pre-flight environment checker (`scripts/preflight.py`)
- **ID:** `MNT-31` | **Group:** `Maintenance` | **Labels:** `devex`, `tech`
- **Priority:** `P3` | **Size:** `XS` | **Status:** `Backlog`
- **Proposed By:** `Engineer` | **Lead Role:** `Engineer`
- **Dependencies:** None | **CODEOWNERS:** No

**Why It Matters (Evidence):**
Release 1 hit repeated local environment friction: Python interpreter mismatch, missing `coverage`, and assuming `gh` wasn't installed after only checking `PATH`. A tiny stdlib-only checker surfaces the real local setup in one command.

**Draft ATDD Acceptance Criteria:**
- **Given** a local checkout, **when** `python scripts/preflight.py` runs using only the Python stdlib, **then** it reports Python `3.12` version status, whether `coverage` is importable, and `gh` CLI availability (checking both `PATH` and standard Windows paths including `C:\Program Files\GitHub CLI\gh.exe`) with clear exit status/output.

---

### `MNT-32` — Add stdlib Markdown relative-link checker + fix `README.md:72-81` prose nit
- **ID:** `MNT-32` | **Group:** `Maintenance` | **Labels:** `docs`, `ci`, `test`
- **Priority:** `P3` | **Size:** `XS` | **Status:** `Backlog`
- **Proposed By:** `Reviewer` | **Lead Role:** `Reviewer`
- **Dependencies:** None | **CODEOWNERS:** No

**Why It Matters (Evidence):**
As documentation grows (`docs/adr/`, `docs/retrospectives/`, `docs/release-notes/`), relative links can silently rot, and small prose mismatches linger (e.g., `README.md:72-81` says "6-step loop" while listing 7 bullets). A tiny stdlib link checker catches broken relative links automatically while fixing the prose nit.

**Draft ATDD Acceptance Criteria:**
- **Given** repository Markdown files, **when** the stdlib relative-link checker runs locally or in CI, **then** it validates that all relative file links resolve to existing files (ignoring external `http(s)` URLs and code fences), and `README.md:72-81` accurately matches the bullet count of the ATDD loop.

---

### `MNT-33` — Credit & document `ai-dev-team` origins in `README.md`
- **ID:** `MNT-33` | **Group:** `Maintenance` | **Labels:** `docs`
- **Priority:** `P2` | **Size:** `XS` | **Status:** `Done` *(PR #13, merged `a4eb329`)*
- **Proposed By:** `PO` | **Lead Role:** `Engineer`
- **Dependencies:** None | **CODEOWNERS:** No

**Why It Matters (Evidence):**
`README.md` currently documents the AI dev team setup, roles, and ATDD loop, but makes **zero mention** of its origin repository: `https://github.com/FarligeFar/ai-dev-team` (bootstrapped from `ai-dev-team@4aadba8` in commit `dd98f2d` with the Antigravity adapter and ATDD enabled).

**Draft ATDD Acceptance Criteria:**
- **Given** the AI Dev Team section in `README.md`, **when** reviewed as a front-door entry point, **then**:
  1. It credits and links `https://github.com/FarligeFar/ai-dev-team`.
  2. It briefly explains how the team was adopted/bootstrapped into this repo (baseline `ai-dev-team@4aadba8`, commit `dd98f2d`, Antigravity adapter in `.agents/`, ATDD enabled).
  3. All existing relative links remain valid *(note: the `README.md:72-81` prose nit `"6-step loop"` vs. 7 bullets may be noted for a clean co-edit or left in `MNT-32`)*.

---

### `MNT-34` — Give `submit_guess()` a dedicated post-finish status
- **ID:** `MNT-34` | **Group:** `Maintenance` | **Labels:** `tech`, `test`
- **Priority:** `P3` | **Size:** `XS` | **Status:** `Done` *(PR #20, b121ed0)*
- **Proposed By:** `Reviewer` | **Lead Role:** `Engineer`
- **Dependencies:** `MNT-13` *(soft before `DEV-01`)* | **CODEOWNERS:** No

**Why It Matters (Evidence):**
`guess.py:76-83` currently returns `status="invalid"` after a lost/finished round. Before `DEV-01` introduces real `max_attempts` loss states, giving post-finish submissions a dedicated status keeps callers and UI layers from conflating invalid input with an already-finished round.

**Draft ATDD Acceptance Criteria:**
- **Given** a finished game round, **when** `submit_guess()` is called again, **then** it returns a dedicated post-finish status (distinct from `"invalid"`) without mutating `attempts` or round outcome.

---

### `MNT-35` — Promote `ADR-001` from `Proposed` to `Accepted` & sync with final `MNT-13` API
- **ID:** `MNT-35` | **Group:** `Maintenance` | **Labels:** `docs`, `tech`
- **Priority:** `P3` | **Size:** `XS` | **Status:** `Done` *(PR #20, b121ed0; 2-line round_over sync in PR #21, 7de5eff)*
- **Proposed By:** `Architect` | **Lead Role:** `Architect`
- **Dependencies:** `MNT-13` | **CODEOWNERS:** No

**Why It Matters (Evidence):**
Now that `MNT-13` is live on `main` (`6f750fd`), `docs/adr/001-game-engine-contract.md` should be promoted from `Proposed` to `Accepted` and synced with the exact implemented public API to prevent contract drift heading into Release 3.

**Draft ATDD Acceptance Criteria:**
- **Given** `docs/adr/001-game-engine-contract.md` and merged `guess.py` (`6f750fd`), **when** reviewed by `Architect` and `Engineer`, **then** `ADR-001` status is `Accepted` and every documented function signature, return type, and status matches the live code.

---

### `MNT-36` — Scope-based AT runner & reuse-first policy
- **ID:** `MNT-36` | **Group:** `Maintenance` | **Labels:** `ci`, `test`, `docs`
- **Priority:** `P1` | **Size:** `XS` | **Status:** `Backlog`
- **Proposed By:** `PO / QA Manager` | **Lead Role:** `QA Tester`
- **Dependencies:** None | **CODEOWNERS:** Yes (`/.github/workflows/`)
- **Test Target:** `doc/spike checklist` *(+ CI PR check)*

**Why It Matters (Evidence):**
Running the entire `tests/acceptance/` suite on every PR and adding a new AT file for every change to an existing feature wastes CI time and review tokens. Adopting a reuse-first policy with scoped AT execution keeps feedback fast and lean heading into Release 4.

**Draft ATDD Acceptance Criteria:**
- **Given** a requirement change on an existing feature, **when** updating acceptance tests, **then** its existing `tests/acceptance/test_*.py` file is updated and only that scoped file is run; new AT files are added only for new features.
- **Given** `.github/workflows/acceptance-check.yml`, **when** a PR runs the acceptance check, **then** it runs only changed/added `tests/acceptance/test_*.py` files to save time and tokens.
- **Given** `docs/test-strategy.md`, **when** reviewed, **then** the reuse-first and scoped AT runner rule is clearly documented.

---

### `MNT-37` — Split `Done` items from `docs/backlog.md` into compact `docs/features.md` with code & test links
- **ID:** `MNT-37` | **Group:** `Maintenance` | **Labels:** `docs`, `devex`, `test`
- **Priority:** `P1` | **Size:** `S` | **Status:** `Backlog`
- **Proposed By:** `PO / QA Manager` | **Lead Role:** `Architect`
- **Dependencies:** None *(pair with `MNT-36` & `MNT-32` link checker)* | **CODEOWNERS:** No
- **Test Target:** `doc/spike checklist`

**Why It Matters (Evidence):**
Keeping all completed item cards inline inflates `docs/backlog.md` to ~16–18k tokens per read. Moving `Done` items into a compact `docs/features.md` index cuts `docs/backlog.md` roughly in half (~16–18k → ~8–10k tokens per read) while keeping shipped capabilities traceable to code and tests.

**Draft ATDD Acceptance Criteria:**
- **Given** `docs/features.md`, **when** `Done` items are migrated out of `docs/backlog.md`, **then** `docs/features.md` uses compact columns: `ID | Capability | Code / Entrypoint | Locked Test(s) & Layer | Scoped Run Command | PR / Release / ADR`, and detailed release prose remains in `docs/release-notes/`.
- **Given** inbound `#anchor` links from `docs/retrospectives/`, `docs/release-notes/`, and `docs/adr/001-game-engine-contract.md`, **when** the split is applied, **then** all inbound `#anchor` links are preserved or updated with zero broken references.

---

### `MNT-38` — Add `requirements-dev.txt` pinning `coverage>=7,<8` for local/CI parity
- **ID:** `MNT-38` | **Group:** `Maintenance` | **Labels:** `devex`, `ci`
- **Priority:** `P2` | **Size:** `XS` | **Status:** `Backlog`
- **Proposed By:** `Engineer + QA Tester` | **Lead Role:** `Engineer`
- **Dependencies:** None | **CODEOWNERS:** No *(Yes if also updating `python-tests.yml`)*
- **Test Target:** `doc/spike checklist`

**Why It Matters (Evidence):**
PR #21 first push (`7ae9663`) hit `82% < --fail-under=90` in CI because the local environment lacked `coverage` to catch the coverage drop before pushing.

**Draft ATDD Acceptance Criteria:**
- **Given** `requirements-dev.txt` at the repo root, **when** contributors or CI install dev dependencies, **then** `requirements-dev.txt` pins `coverage>=7,<8` and local/CI install uses the same pin.

---

### `MNT-39` — Add Release-Tag Accuracy Gate to `playbooks/pr-checklist.md`
- **ID:** `MNT-39` | **Group:** `Maintenance` | **Labels:** `docs`, `devex`
- **Priority:** `P2` | **Size:** `XS` | **Status:** `Backlog`
- **Proposed By:** `Reviewer` | **Lead Role:** `Reviewer`
- **Dependencies:** None | **CODEOWNERS:** No
- **Test Target:** `doc/spike checklist`

**Why It Matters (Evidence):**
PR #22 initially shipped `r3-final.md` pointing at `7de5eff` while targeting `6e0fbea` until the PO caught the mismatch during review.

**Draft ATDD Acceptance Criteria:**
- **Given** `playbooks/pr-checklist.md`, **when** reviewed for release-tag readiness, **then** it includes a compact checklist verifying: target SHA, PR range, 5-column Delivered Items format (`r2-final.md` / `r3-final.md`), exact CI/coverage counts, Reviewer sign-off, and zero "Coming Next" / roadmap leakage.

---

### `MNT-40` — Add `ADR-002` web/API boundary & shared JSON conformance vectors
- **ID:** `MNT-40` | **Group:** `Maintenance` | **Labels:** `docs`, `test`
- **Priority:** `P3` | **Size:** `XS` | **Status:** `Backlog`
- **Proposed By:** `Architect` | **Lead Role:** `Architect`
- **Dependencies:** `MNT-35` *(before `DEV-03` & `DEV-10` diverge)* | **CODEOWNERS:** No
- **Test Target:** `doc/spike checklist`

**Why It Matters (Evidence):**
Without a shared boundary ADR and conformance vectors, future static JS (`DEV-03` Option A) and Python backend (`DEV-10` Option B) implementations can silently diverge from `guess.py`.

**Draft ATDD Acceptance Criteria:**
- **Given** `docs/adr/002-web-api-and-parity.md` and its paired JSON test-vector file, **when** reviewed by `Architect` and `Engineer`, **then** it defines the web/API boundary and includes a tiny JSON table of canonical `parse_guess`/`submit_guess` inputs and expected outcomes keeping JS and Python behavior identical to `guess.py`.

---

### `MNT-41` — Add `DEV-04` Safety & Moderation Spec (`docs/leaderboard-safety.md`)
- **ID:** `MNT-41` | **Group:** `Maintenance` | **Labels:** `security`, `docs`
- **Priority:** `P2` | **Size:** `XS` | **Status:** `Backlog`
- **Proposed By:** `Reviewer` | **Lead Role:** `Reviewer`
- **Dependencies:** None *(before `DEV-04` / `DEV-10` code)* | **CODEOWNERS:** No
- **Test Target:** `doc/spike checklist`

**Why It Matters (Evidence):**
Locks PO-mandated profanity/content moderation and technical safety checks before UI or storage code is written for `DEV-04` or `DEV-10`.

**Draft ATDD Acceptance Criteria:**
- **Given** `docs/leaderboard-safety.md`, **when** reviewed by `Reviewer` and PO, **then** it defines XSS output escaping, 30-char backend/storage cap, control-char/newline stripping, and the profanity-moderation strategy.

---

## New Development Backlog

### `DEV-01` — Configurable difficulty / range & optional max-attempts limit
- **ID:** `DEV-01` | **Group:** `New Development` | **Labels:** `feature`, `test`
- **Priority:** `P3` | **Size:** `M` | **Status:** `Done` *(PR #21, 7de5eff — DIFFICULTY_PRESETS, argparse CLI, loss reveal, GameConfig fixes)*
- **Proposed By:** `Engineer` | **Lead Role:** `Engineer`
- **Dependencies:** `MNT-11`, `MNT-12`, `MNT-13` | **CODEOWNERS:** Yes (`/tests/acceptance/`)

**Why It Matters (Evidence):**
The game is currently hardcoded to `1–100` (`guess.py:13,15`) with unlimited attempts. Supporting selectable difficulty presets (e.g., Easy/Medium/Hard) or custom bounds plus an optional max-attempts cap adds meaningful replayability without over-engineering.

**Draft ATDD Acceptance Criteria:**
- **Given** a game started with default settings, **when** the player makes no difficulty change, **then** behavior defaults to `1–100` with unlimited attempts (backward compatible).
- **Given** a game configured with a custom range `(min_val, max_val)` and `max_attempts=N`, **when** the player fails to guess within `N` valid attempts, **then** the round ends with a loss message revealing the secret number and prompts to replay.
- **Shortcut audit:** Verify invalid/out-of-range guesses do not consume one of the `N` allowed attempts, and winning on exactly attempt `N` counts as a win.

---

### `DEV-02` — Session score & win-streak tracking across replays *(Needs PO Shaping)*
- **ID:** `DEV-02` | **Group:** `New Development` | **Labels:** `feature`, `test`
- **Priority:** `P3` | **Size:** `S` | **Status:** `Backlog`
- **Proposed By:** `Architect` | **Lead Role:** `Architect`
- **Dependencies:** `MNT-10`, `MNT-13` | **CODEOWNERS:** Yes (`/tests/acceptance/`)

**Why It Matters (Evidence):**
Right now replays discard all session context (`guess.py:17,38`). Tracking lightweight in-memory session stats (rounds played, wins, best/fewest attempts, elapsed time, current streak) displayed in a scoreboard motivates replay without adding persistence files or external dependencies. **PO Refinement:** Score = number of tries to guess the correct **number** + elapsed time (measured from round start to correct guess via monotonic clock). Visible in scoreboard; highest score = lowest number of tries; ties broken by lowest elapsed time. **Remaining shaping question:** display precision (whole seconds vs. decimals) & whether win-streak stays alongside tries + time.

**Draft ATDD Acceptance Criteria:**
- **Given** a player plays 2+ rounds in one session and wins in `5` attempts (`12.4s`) then `3` attempts (`8.1s`), **when** the scoreboard / session summary is displayed, **then** it ranks by lowest number of tries with ties broken by lowest elapsed time (measured via monotonic clock from round start to correct guess), and displays rounds played (`2`), wins (`2`), best score (`3` tries, `8.1s`), and current streak (`2`, if retained after shaping).
- **Shortcut audit:** Confirm a loss (once `DEV-01` exists) resets the active win streak without overwriting the session's best winning score, and that elapsed time uses a monotonic clock (not wall-clock time).

---

### `DEV-03` — Web-based UI (play online) *(MVP: Option A — Static HTML/CSS/JS on GitHub Pages; Option B → `DEV-10`)*
- **ID:** `DEV-03` | **Group:** `New Development` | **Labels:** `feature`, `ui`
- **Priority:** `P3` | **Size:** `M` | **Status:** `Backlog`
- **Proposed By:** `PO` | **Lead Role:** `Architect` / `Engineer`
- **Dependencies:** `MNT-06`, `MNT-12`, `MNT-13` *(`MNT-06` CI secret scan required before leaving spike/shaping; `DEV-04` and `DEV-05` ship in v1 if sufficiently groomed)* | **CODEOWNERS:** Yes (`/tests/acceptance/`)

**Why It Matters (Evidence):**
Currently the game is a local CLI script (`guess.py`). Providing a browser-playable UI removes the Python installation barrier and enables sharing via a URL. **PO Decision:** **MVP = Option A — Static HTML/CSS/JS hosted on GitHub Pages** (runs in browser without plugins, mobile responsive design, local-only `localStorage` scores). `DEV-04` and `DEV-05` ship in v1 if sufficiently groomed. For the future server-backed Option B (reusing `guess.py` with server-side secret/timer and shared online leaderboard), see **`DEV-10`**.

**Draft ATDD Acceptance Criteria:**
- **Given** the game is served as static HTML/CSS/JS on GitHub Pages (or local static server), **when** a player enters invalid, out-of-range, too-low, too-high, and winning guesses via a desktop or mobile browser without plugins, **then** feedback and attempt count match the core engine contract (`MNT-12`), scores persist locally in `localStorage` only, and the player can start a new round without reloading the page.

---

### `DEV-04` — Hi-score list (leaderboard) *(Needs PO Shaping)*
- **ID:** `DEV-04` | **Group:** `New Development` | **Labels:** `feature`, `tech`, `test`
- **Priority:** `P3` | **Size:** `M` | **Status:** `Backlog` *(Needs PO Shaping)*
- **Proposed By:** `PO` | **Lead Role:** `Engineer`
- **Dependencies:** `MNT-06`, `MNT-12`, `MNT-13` *(`MNT-06` CI secret scan required before leaving spike/shaping; relates to `DEV-02` session stats, `DEV-03` local `localStorage` UI, and `DEV-10` shared online leaderboard)* | **CODEOWNERS:** Yes (`/tests/acceptance/`)

**Why It Matters (Evidence):**
Players currently have no persistent record of best runs across sessions (`guess.py:17,38`). A leaderboard storing player name and score (fewest attempts + elapsed time, plus optional difficulty/timestamp) rewards replayability. **PO Refinement:** Tiebreak rule matches `DEV-02` (lowest tries, then lowest elapsed time). Name entry max `30` chars. **PO requires profanity/content moderation AND mandatory technical safety checks** (XSS output escaping on render, 30-char cap enforced in storage/backend, control-char/newline stripping). **Remaining shaping points:** max entries (e.g., Top 10), separate rankings per `DEV-01` difficulty tier, reject vs. truncate `> 30` chars, empty-name handling, and moderation list/strategy.

**Draft ATDD Acceptance Criteria:**
- **Given** a winning round with player name (`<= 30` chars), attempt count, and elapsed time, **when** the score is submitted, **then** it is persisted across restarts, ranked by lowest tries with ties broken by lowest elapsed time (matching `DEV-02`), and displayed in the leaderboard.
- **Given** an invalid or unsafe player name (empty, `> 30` chars, control characters/newlines, profanity/blocked terms, or HTML/script payload), **when** submitted, **then** control chars/newlines are stripped, the `30`-char cap is enforced in storage/backend, profanity/content moderation is applied, and rendered output is XSS-escaped without corrupting storage or executing markup.
- **Shortcut audit:** Verify saving scores for different difficulty tiers (if `DEV-01` is enabled) does not mix incompatible ranges in the same ranking, and that corrupt/missing local storage initializes cleanly.

---

### `DEV-05` — Game logo & brand asset *(Needs PO Shaping)*
- **ID:** `DEV-05` | **Group:** `New Development` | **Labels:** `design`, `feature`
- **Priority:** `P3` | **Size:** `S` | **Status:** `Backlog` *(Needs PO Shaping)*
- **Proposed By:** `PO` | **Lead Role:** `Architect` *(flag `image-generator` or human designer review)*
- **Dependencies:** `MNT-22` *(feeds into `DEV-03` Web UI)* | **CODEOWNERS:** No

**Why It Matters (Evidence):**
A consistent logo and brand kit prepares the game for the Web UI (`DEV-03`), `README.md` banner, promo materials, and social media (SoMe). **PO Refinement:** Modern style, blue and ice tones; delivery in SVG, PNG, and SoMe banner matching GitHub requirements (**at least `640×320px`**, **`1280×640px` for best display**, **max `1 MB`**). **Ownership confirmed under MIT (`MNT-22`).** Keep SVGs static (no scripts/external URLs). **Remaining confirmation:** `image-generator` drafts for PO pick + optional favicon/ico for `DEV-03`/`DEV-09`.

**Draft ATDD Acceptance Criteria:**
- **Given** approved creative direction from the PO (modern style, blue and ice tones), **when** brand assets are added under an agreed repo path (e.g., `docs/brand/` or `assets/`), **then** deliverables include static `SVG` (no scripts/external URLs), `PNG`, and SoMe banner matching GitHub requirements (`>= 640×320px`, `1280×640px` recommended, `<= 1 MB`), light/dark background legibility check, and ownership/license attribution referencing MIT (`MNT-22`).

---

### `DEV-06` — Spike: Roblox version feasibility *(Needs PO Shaping)*
- **ID:** `DEV-06` | **Group:** `New Development` | **Labels:** `spike`, `tech`, `docs`
- **Priority:** `P3` | **Size:** `S` | **Status:** `Backlog` *(Needs PO Shaping)*
- **Proposed By:** `PO` | **Lead Role:** `Architect`
- **Dependencies:** `MNT-12` (recommended) | **CODEOWNERS:** No

**Why It Matters (Evidence):**
Before committing implementation effort to a Roblox port, the team needs a time-boxed assessment covering Luau/Roblox Studio workflow, Rojo/CI tooling compatibility, asset & publishing requirements, monetization/age-rating policies, and realistic effort estimates compared to the Web UI (`DEV-03`).

**Draft ATDD Acceptance Criteria (Spike Exit Criteria):**
- **Given** a time-box agreed by the PO (e.g., half-day to 1 day), **when** research completes, **then** a concise ADR/recommendation is committed under `docs/` documenting: (1) architecture/workflow (Luau, Roblox Studio, optional Rojo), (2) publishing/monetization/policy constraints, (3) build/test limitations vs. this Python repo, (4) rough effort estimate & risks, and (5) an explicit `Go / No-Go / Defer` recommendation for the PO. No production Roblox code is merged in this spike.

---

### `DEV-07` — Spike: Multiplayer version feasibility *(Needs PO Shaping)*
- **ID:** `DEV-07` | **Group:** `New Development` | **Labels:** `spike`, `tech`, `security`, `docs`
- **Priority:** `P3` | **Size:** `S` | **Status:** `Backlog` *(Needs PO Shaping)*
- **Proposed By:** `PO` | **Lead Role:** `Architect`
- **Dependencies:** `MNT-06`, `MNT-12` *(`MNT-06` CI secret scan required before leaving spike/shaping; informs `DEV-03` & `DEV-04`)* | **CODEOWNERS:** No

**Why It Matters (Evidence):**
Multiplayer fundamentally changes state ownership, hosting cost, and security compared to single-player CLI/web play. A time-boxed spike prevents premature architecture commitments.

**Draft ATDD Acceptance Criteria (Spike Exit Criteria):**
- **Given** a time-box agreed by the PO, **when** research completes, **then** a concise ADR/recommendation is committed under `docs/` comparing: (1) candidate modes (turn-based, concurrent guess, race-to-guess), (2) room/matchmaking & auth options, (3) state sync & hosting/cost trade-offs (e.g., WebSockets/polling/managed backend), (4) **anti-cheat & secret-number confidentiality** (server-authoritative secret, rate limiting, no client leakage), and (5) an explicit `Go / No-Go / Defer` recommendation with phased slice estimates. No production multiplayer code is merged in this spike.

---

### `DEV-08` — Spike: Android app version feasibility *(Needs PO Shaping)*
- **ID:** `DEV-08` | **Group:** `New Development` | **Labels:** `spike`, `tech`, `docs`
- **Priority:** `P3` | **Size:** `S` | **Status:** `Backlog` *(Needs PO Shaping)*
- **Proposed By:** `PO` | **Lead Role:** `Architect`
- **Dependencies:** `MNT-06`, `MNT-12` *(`MNT-06` CI secret scan required before leaving spike/shaping; informs `DEV-03` & `DEV-04`)* | **CODEOWNERS:** No

**Why It Matters (Evidence):**
Shipping an Android app introduces platform tooling, app-store compliance, signing, and offline-vs-online state decisions that should be evaluated in a time-boxed spike before committing development effort.

**Draft ATDD Acceptance Criteria (Spike Exit Criteria):**
- **Given** a time-box agreed by the PO, **when** research completes, **then** a concise ADR/recommendation is committed under `docs/` comparing: (1) stack options — native Kotlin vs. cross-platform (Flutter / Kivy / BeeWare) vs. PWA / TWA wrapper around `DEV-03` Web UI, (2) APK/AAB signing, Play Store publishing/developer account/policy requirements, (3) offline play & hi-score sync strategy with `DEV-04`, (4) rough effort estimate & CI/build trade-offs, and (5) an explicit `Go / No-Go / Defer` recommendation. No production Android code is merged in this spike.

---

### `DEV-09` — Package original version as standalone PC executable *(Needs PO Shaping)*
- **ID:** `DEV-09` | **Group:** `New Development` | **Labels:** `feature`, `tech`, `devex`
- **Priority:** `P3` | **Size:** `M` | **Status:** `Backlog` *(Needs PO Shaping)*
- **Proposed By:** `PO` | **Lead Role:** `Engineer`
- **Dependencies:** `MNT-08`, `MNT-10` *(optional: `MNT-12`/`MNT-13`, `DEV-05` icon)* | **CODEOWNERS:** Yes (`/.github/workflows/` if build artifact CI added)

- **Why It Matters (Evidence):**
End users currently need Python installed to run `guess.py`. Packaging the original CLI game as a standalone executable (e.g., Windows `.exe` via PyInstaller, Nuitka, or cx_Freeze) lets players launch it directly by double-clicking. **PO shaping points:** bundler choice, target OSes (Windows-only vs. macOS/Linux matrix), embedding the `DEV-05` app icon (requires `.ico` export from `DEV-05`), `.gitignore` additions for build outputs (`dist/`, `build/`, `*.spec`), optional GitHub Releases CI build, and antivirus false-positive / code-signing expectations.

**Draft ATDD Acceptance Criteria:**
- **Given** a clean Windows environment without Python installed (or isolated subprocess), **when** the packaged executable is launched directly, **then** the game plays through invalid, out-of-range (if `MNT-11` merged), low, high, winning, and replay flows without `UnicodeEncodeError` (`MNT-08`) or `RecursionError` (`MNT-10`), and waits for user confirmation (e.g., `"Press Enter to exit..."`) before closing on quit so the console window does not vanish immediately.
- **Given** the packaging documentation/workflow, **when** a contributor inspects release outputs, **then** SHA-256 checksums, target OS/arch, and any unsigned-binary SmartScreen/AV caveats are documented (no secrets/certs committed).

---

### `DEV-10` — Server-backed Web UI & shared online leaderboard *(Option B — future follow-up to `DEV-03`)*
- **ID:** `DEV-10` | **Group:** `New Development` | **Labels:** `feature`, `ui`, `security`, `tech`
- **Priority:** `P3` | **Size:** `M` | **Status:** `Backlog` *(Needs PO Shaping)*
- **Proposed By:** `PO` | **Lead Role:** `Architect` / `Engineer`
- **Dependencies:** `MNT-22`, `MNT-23`, `DEV-03`, `DEV-04` | **CODEOWNERS:** Yes (`/tests/acceptance/`)

**Why It Matters (Evidence):**
While `DEV-03` ships Option A (static HTML/CSS/JS on GitHub Pages with local-only `localStorage` scores), a future server-backed Option B enables authoritative anti-cheat gameplay and a shared online leaderboard across all players. **Team-recommended Option B architecture:** Python server (stdlib or FastAPI) + plain responsive HTML/JS hosted on Render, Fly.io, or Railway, reusing `guess.py` directly, keeping `secret_number` and the monotonic timer **server-side** (`ADR-001`), applying rate limiting, and backing a shared online `DEV-04` leaderboard (SQLite/DB) with XSS output escaping, 30-char backend cap, control-char/newline stripping, and profanity/content moderation.

**Draft ATDD Acceptance Criteria:**
- **Given** the server-backed web app is running against the Python `guess.py` core engine (`ADR-001`), **when** a player starts a round and submits guesses via the responsive HTML/JS UI, **then** `secret_number` and the monotonic timer remain strictly **server-side** (never exposed in client-visible HTML, JSON, headers, or logs), feedback and attempt counts match `guess.py`, and excessive requests are rate-limited.
- **Given** a winning round submitted to the shared online `DEV-04` leaderboard (SQLite/DB), **when** a player submits a name (valid or unsafe), **then** the backend enforces the `30`-char cap, strips control chars/newlines, applies profanity/content moderation, ranks by lowest tries then lowest elapsed time, and escapes all rendered output against XSS.
- **Shortcut audit:** Verify client-supplied elapsed times or scores cannot override server-computed values, and that `MNT-22` (`LICENSE`) and `MNT-23` (`SECURITY.md`) are in place before public deployment.

---

## Suggested Release Slices

*(Non-binding proposal — Product Owner decides final ordering.)*

| Slice | Target Items | Goal |
| :--- | :--- | :--- |
| **Release 1 — Baseline Safety & Test Net** *(**`Done`** — 3 Waves, 9/9 items)* | **Wave 1 — `Done (PR #5, fed119f)`:** `MNT-14`, `MNT-01`, `MNT-02`, `MNT-05`, `MNT-12`<br>**Wave 2 — `Done (PR #7, ec2fd7f / merged fe9133d)`:** `MNT-03` + `MNT-09` *(unit tests in `test_guess.py`)*<br>**Wave 3 — `Done`:** `MNT-04` *(PR #8, `aa0895c` / merged `60ad2c7`)* → `MNT-07` *(PR #9, `75b28a4` / merged `fcfd3ee`, `--fail-under=90`)* | Rewrite `README.md` to showcase the project/AI team, audit git history, align local/CI devex, harden workflows, lock game-engine ADR, cover baseline `check_guess()` & replay, fix Unicode `isdigit()` (`"²"`) bug via true ATDD red-on-base, and lock the CI coverage floor (`--fail-under=90`). |
| **Release 2 — *"Rock-Solid Game & Hardened CI"*** *(**`Done`** — PR #13–#17, `6f750fd`)* | 1. `MNT-15` + `MNT-28` *(**`Done`** PR #17, `6f750fd`: Node.js 24 majors + immutable SHA pinning)*<br>2. `MNT-06` *(**`Done`** PR #17, `6f750fd`: automated PR secret scanning via `gitleaks`, read-only)*<br>3. `MNT-19` *(**`Done`** PR #13, `a4eb329`: `.github/pull_request_template.md`)*<br>4. `MNT-33` *(**`Done`** PR #13, `a4eb329`: credit & document `ai-dev-team` origins in `README.md`)*<br>5. `MNT-27` *(**`Done`** PR #13, `a4eb329`: unmocked CLI subprocess smoke test in `test_guess.py`)*<br>6. `MNT-08` *(**`Done`** PR #14, `27c798c`: Windows `cp1252` emoji safety at stdout boundary)*<br>7. `MNT-10` *(**`Done`** PR #15, `2879560`: iterative replay loop)*<br>8. `MNT-11` *(**`Done`** PR #16, `6b73037`: reject out-of-range `1–100` without counting an attempt)*<br>9. `MNT-13` *(**`Done`** PR #17, `6f750fd`: decouple core logic from CLI I/O)*<br>*Deferred to Release 3+: `MNT-16`–`MNT-18`, `MNT-20`–`MNT-26`, `MNT-29`–`MNT-32`, `MNT-34`–`MNT-35`, and `DEV-01`–`DEV-09`.* | Harden CI/workflows and add PR template, `ai-dev-team` attribution in `README.md`, & real CLI smoke test, fix `cp1252` stdout boundary, iterative replay loop, and `1–100` range validation serially on `guess.py`, then decouple core logic behind `MNT-12` ADR to unblock R3/R4. |
| **Release 3 — Core Product Enhancements & Discovery** *(**`Done`** — PR #19–#21, `7de5eff`, 8/8 items)* | 1. `MNT-16` *(**`Done`** PR #20, `b121ed0`)*<br>2. `MNT-20` *(**`Done`** PR #20, `b121ed0`; Test Pyramid Guardrail updated in PR #21, `7de5eff`)*<br>3. `MNT-22` *(**`Done`** PR #20, `b121ed0` — MIT, Copyright (c) 2026 FarligeFar)*<br>4. `MNT-29` *(**`Done`** PR #20, `b121ed0` — `actionlint` v1.7.12 + SHA-256 verified)*<br>5. `MNT-34` *(**`Done`** PR #20, `b121ed0`)*<br>6. `MNT-35` *(**`Done`** PR #20, `b121ed0`; 2-line `round_over` sync in PR #21, `7de5eff`)*<br>7. `MNT-25` *(**`Done`** PR #21, `7de5eff`)*<br>8. `DEV-01` *(**`Done`** PR #21, `7de5eff` — `DIFFICULTY_PRESETS`, `argparse` CLI, loss reveal, `GameConfig` fixes)* | Lock `Test Target` & Test Strategy, add MIT `LICENSE`, add `actionlint` CI validation, add dedicated post-finish status (`round_over`), promote `ADR-001` to `Accepted`, document architecture (`docs/architecture.md`), and ship configurable difficulty / range & optional max-attempts (`DEV-01`). |
| **Release 4 — Distribution, Online Experience & Persistence** | `DEV-03`, `DEV-04`, `DEV-09` *(R4 refinement candidates: `MNT-36`, `MNT-37`, `DEV-10` — future Option B follow-up to `DEV-03`)* | Ship standalone PC executable (`DEV-09`, using `MNT-08`/`MNT-10` + `DEV-05` `.ico`), browser-playable Web UI (`DEV-03`, using `MNT-12`/`MNT-13` engine + `DEV-05` logo), and persistent hi-score leaderboard (`DEV-04`), informed by `DEV-07`/`DEV-08` spike findings. Pair R4 kickoff with high-priority devex/CI refinements `MNT-36` (scope-based AT runner) & `MNT-37` (split `Done` items to `docs/features.md`). |

**Critical Path to R3/R4:** `MNT-04` → `MNT-11` → `MNT-13` *(with `MNT-12` parallel)* → `DEV-01` / `DEV-03` / `DEV-04`.

---

## Recently Completed (PR #3 — `c370658`)

The following items were already merged in PR #3 (`c370658`) and are intentionally excluded from open backlog work:

| Completed Item | Where |
| :--- | :--- |
| Add `.gitignore` and untrack `.coverage` + `__pycache__/*.pyc` | Repo root |
| Fix VS Code unittest discovery (`test_*.py` matches `test_guess.py`) | `.vscode/settings.json` |
| Generate HTML coverage report (`coverage html`) and upload `htmlcov/` artifact | `.github/workflows/python-tests.yml` |
| Set least-privilege `permissions: contents: read` | `.github/workflows/python-tests.yml`, `acceptance-check.yml` |
| Upgrade actions to `actions/checkout@v4` and `actions/setup-python@v5` | `.github/workflows/python-tests.yml`, `acceptance-check.yml` |

---

## How to Add or Promote an Item

1. Add a new row to the Overview Table (`MNT-XX` or `DEV-XX`) with group, labels, priority, size, `Status: Backlog`, proposer, and dependencies.
2. Write the detailed card with exact `file:line` evidence, black-box **Given / When / Then** draft acceptance criteria, and an explicit **`Test Target`** field using one of the three canonical values:
   - `tests/acceptance/` (red-on-base) — new behavior or bug fix that fails on base commit under `acceptance-check.yml`
   - `test_*.py` (characterization) — tests for *already-working* behavior (must NOT go in `tests/acceptance/`)
   - `doc/spike checklist` — docs-only, process-only, workflow-only, or time-boxed spike items
3. Promote to `Ready` only after the ATDD contract and acceptance criteria are locked per [`features/acceptance-driven-dev/atdd-loop.md`](../features/acceptance-driven-dev/atdd-loop.md) — no waivers.
