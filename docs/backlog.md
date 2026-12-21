# NumberGuessingGame — Product & Engineering Backlog

- **Last Updated:** `2026-12-21`
- **Baseline Commit:** `c370658` (`main`, post-PR #3)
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
| `MNT-01` | One-time git history secret & metadata scan | Maintenance | `security`, `tech` | P1 | XS | Backlog | Reviewer | Reviewer | None |
| `MNT-02` | Standardize local Python 3.12 + `coverage` devex docs | Maintenance | `devex`, `docs` | P1 | S | Backlog | Engineer | Engineer | None |
| `MNT-03` | Direct unit tests for `check_guess()` boundary values & exact return strings | Maintenance | `test` | P1 | S | Backlog | QA Tester | QA Tester | None |
| `MNT-04` | Invalid input handling, attempt counter accuracy & Unicode `isdigit()` (`"²"`) bug | Maintenance | `test`, `bug` | P1 | S | Backlog | QA Tester | QA Tester | None |
| `MNT-05` | Harden `acceptance-check.yml` SHA interpolation via `env:` & pin `coverage>=7,<8` | Maintenance | `ci`, `security`, `tech` | P2 | XS | Backlog | Engineer | Reviewer | None |
| `MNT-06` | Add automated secret scanning to PR CI (`gitleaks` or equivalent) | Maintenance | `security`, `ci` | P2 | S | Backlog | Engineer | Reviewer | `MNT-01` |
| `MNT-07` | Enforce CI coverage floor (`--fail-under=<N>`) in `python-tests.yml` | Maintenance | `ci`, `test` | P2 | XS | Backlog | Engineer | Reviewer, QA Tester | `MNT-03`, `MNT-04`, `MNT-05`, `MNT-09` |
| `MNT-08` | Windows non-UTF-8 emoji safety (`cp1252` `UnicodeEncodeError`) | Maintenance | `bug`, `tech` | P2 | S | Backlog | Engineer | Reviewer | None |
| `MNT-09` | Test replay flow (`yes`, `y`, `no`), normalization & state reset | Maintenance | `test`, `tech` | P2 | S | Backlog | QA Tester | QA Tester | None |
| `MNT-10` | Refactor recursive `play_game()` replay into an iterative loop | Maintenance | `tech`, `bug` | P2 | XS | Backlog | Engineer | Engineer | `MNT-09` |
| `MNT-11` | Validate out-of-range guesses (`1–100`) without penalizing attempts *(PO framing call)* | Maintenance | `bug`, `test` | P2 | S | Backlog | Engineer | QA Tester, Engineer | `MNT-04` |
| `MNT-12` | Lightweight ADR: game-engine API contract & state model | Maintenance | `docs`, `tech` | P2 | XS | Backlog | Architect | Architect | None |
| `MNT-13` | Decouple core game logic from CLI I/O (`input`/`print`/`random`) | Maintenance | `tech`, `test` | P2 | S | Backlog | Engineer | Engineer | `MNT-04`, `MNT-08`, `MNT-10`, `MNT-11`, `MNT-12` |
| `MNT-14` | Rewrite `README.md` to showcase game, AI dev team & ATDD workflow | Maintenance | `docs`, `devex` | P1 | S | Backlog | Engineer | PO | None *(soft overlap: `MNT-02`)* |

### New Development

| ID | Title | Group | Labels | Priority | Size | Status | Lead Role | Proposed By | Dependencies |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `DEV-01` | Configurable difficulty / range & optional max-attempts limit | New Development | `feature`, `test` | P3 | M | Backlog | Engineer | Engineer | `MNT-11`, `MNT-12`, `MNT-13` |
| `DEV-02` | Session score & win-streak tracking across replays *(Needs PO Shaping)* | New Development | `feature`, `test` | P3 | S | Backlog | Architect | Architect | `MNT-10`, `MNT-13` |
| `DEV-03` | Web-based UI (play online) *(Needs PO Shaping)* | New Development | `feature`, `ui` | P3 | M | Backlog | Architect | PO | `MNT-06`, `MNT-12`, `MNT-13` |
| `DEV-04` | Hi-score list (leaderboard) *(Needs PO Shaping)* | New Development | `feature`, `tech`, `test` | P3 | M | Backlog | Engineer | PO | `MNT-06`, `MNT-12`, `MNT-13` |
| `DEV-05` | Game logo & brand asset *(Needs PO Shaping)* | New Development | `design`, `feature` | P3 | S | Backlog | Architect | PO | None |
| `DEV-06` | Spike: Roblox version feasibility *(Needs PO Shaping)* | New Development | `spike`, `tech`, `docs` | P3 | S | Backlog | Architect | PO | `MNT-12` (recommended) |
| `DEV-07` | Spike: Multiplayer version feasibility *(Needs PO Shaping)* | New Development | `spike`, `tech`, `security`, `docs` | P3 | S | Backlog | Architect | PO | `MNT-06`, `MNT-12` |
| `DEV-08` | Spike: Android app version feasibility *(Needs PO Shaping)* | New Development | `spike`, `tech`, `docs` | P3 | S | Backlog | Architect | PO | `MNT-12` (recommended) |
| `DEV-09` | Package original version as standalone PC executable *(Needs PO Shaping)* | New Development | `feature`, `tech`, `devex` | P3 | M | Backlog | Engineer | PO | `MNT-08`, `MNT-10` |

---

## Maintenance Backlog

### `MNT-01` — One-time git history secret & metadata scan
- **ID:** `MNT-01` | **Group:** `Maintenance` | **Labels:** `security`, `tech`
- **Priority:** `P1` | **Size:** `XS` | **Status:** `Backlog`
- **Proposed By:** `Reviewer` | **Lead Role:** `Reviewer`
- **Dependencies:** None | **CODEOWNERS:** No

**Why It Matters (Evidence):**
Before adding automated CI secret scanning (`MNT-06`), the existing git history (including pre-PR #3 commits that previously tracked `.coverage` and `__pycache__/*.pyc`) should be audited once for leaked credentials, tokens, local paths, or PII.

**Draft ATDD Acceptance Criteria:**
- **Given** the full git history up to `main`, **when** the history scan runs using an approved read-only scanner (or git log/object audit), **then** a summary report records scanner/command, exit code, and 0 unaddressed secrets (or escalates findings for rotation without editing history unilaterally).

---

### `MNT-02` — Standardize local Python 3.12 + `coverage` devex docs
- **ID:** `MNT-02` | **Group:** `Maintenance` | **Labels:** `devex`, `docs`
- **Priority:** `P1` | **Size:** `S` | **Status:** `Backlog`
- **Proposed By:** `Engineer` | **Lead Role:** `Engineer`
- **Dependencies:** None | **CODEOWNERS:** No

- **Why It Matters (Evidence):**
`AGENTS.md` notes that `coverage` is not installed in the local bootstrap environment, so contributors hit a mismatch with `.github/workflows/python-tests.yml` (lines 23–29). Adding concise local setup docs (Python 3.12, optional `.venv`, `coverage` install/run commands) aligns local and CI verification. *(Soft dependency: align the documented local `coverage` pin with `MNT-05` — `coverage>=7,<8`. Soft overlap: coordinate with `MNT-14` so both reference/update the same `README.md` setup section without colliding in parallel. Note: CI `htmlcov/` upload is already completed in PR #3.)*

**Draft ATDD Acceptance Criteria:**
- **Given** a fresh clone with Python 3.12, **when** a contributor follows the setup steps documented in `README.md` (or `docs/`), **then** creating an optional `.venv`, installing `coverage`, and running `coverage run -m unittest discover -v` succeeds cleanly without modifying tracked repo files.

---

### `MNT-03` — Direct unit tests for `check_guess()` boundary values & exact return strings
- **ID:** `MNT-03` | **Group:** `Maintenance` | **Labels:** `test`
- **Priority:** `P1` | **Size:** `S` | **Status:** `Backlog`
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
- **Priority:** `P1` | **Size:** `S` | **Status:** `Backlog`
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
- **Priority:** `P2` | **Size:** `XS` | **Status:** `Backlog`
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
- **Priority:** `P2` | **Size:** `S` | **Status:** `Backlog`
- **Proposed By:** `Reviewer` | **Lead Role:** `Engineer`
- **Dependencies:** `MNT-01` | **CODEOWNERS:** Yes (`/.github/workflows/`)

**Why It Matters (Evidence):**
Currently no PR check prevents accidental commits of secrets, tokens, or `.env` files. Adding a lightweight, read-only secret-scanning workflow enforces defense-in-depth beyond prompt-level guardrails in `AGENTS.md`.

**Draft ATDD Acceptance Criteria:**
- **Given** a pull request against `main`, **when** the secret-scanning CI job runs with `permissions: contents: read`, **then** it scans PR commits using a pinned action version/SHA, passes cleanly on the repo baseline, and fails if a test secret pattern is introduced in a non-merged verification branch.

---

### `MNT-07` — Enforce CI coverage floor (`--fail-under=<N>`) in `python-tests.yml`
- **ID:** `MNT-07` | **Group:** `Maintenance` | **Labels:** `ci`, `test`
- **Priority:** `P2` | **Size:** `XS` | **Status:** `Backlog`
- **Proposed By:** `Reviewer`, `QA Tester` | **Lead Role:** `Engineer`
- **Dependencies:** `MNT-03`, `MNT-04`, `MNT-05`, `MNT-09` *(serialize after `MNT-05` on `python-tests.yml`, and after `MNT-03`/`MNT-04`/`MNT-09` so the floor includes replay lines)* | **CODEOWNERS:** Yes (`/.github/workflows/`)

**Why It Matters (Evidence):**
`.github/workflows/python-tests.yml` (line 28) runs `coverage report -m` without `--fail-under=<N>`, so coverage regressions pass CI silently. *(Deduped Reviewer #4 + QA #5; `coverage html` and artifact upload are already done in PR #3.)*

**Draft ATDD Acceptance Criteria:**
- **Given** the PR test suite passes after `MNT-03` and `MNT-04`, **when** `coverage report -m --fail-under=<N>` runs in CI (recommended initial floor: `85` or baseline minus small buffer, confirmed by PO), **then** CI exits `0` at or above `<N>%` and fails non-zero if coverage drops below `<N>%`.

---

### `MNT-08` — Windows non-UTF-8 emoji safety (`cp1252` `UnicodeEncodeError`)
- **ID:** `MNT-08` | **Group:** `Maintenance` | **Labels:** `bug`, `tech`
- **Priority:** `P2` | **Size:** `S` | **Status:** `Backlog`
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
- **Priority:** `P2` | **Size:** `S` | **Status:** `Backlog`
- **Proposed By:** `QA Tester` | **Lead Role:** `QA Tester`
- **Dependencies:** None | **CODEOWNERS:** Yes (`/tests/acceptance/`)

**Why It Matters (Evidence):**
`test_guess.py` only tests `'no'` on replay (`line 8`). The replay normalization (`strip().lower()` at `guess.py:35`), `'yes'`/`'y'` acceptance (`guess.py:36`), attempt counter reset, and new secret selection are untested.

**Draft ATDD Acceptance Criteria:**
- **Given** a completed round, **when** the player answers `"  YES  "`, `"y"`, or `"no"`, **then** `"  YES  "` and `"y"` start a new round with `attempts` reset to `0` and a newly drawn `secret_number`, while `"no"` (or any unrecognized replay answer, e.g., `"maybe"`) prints the exit message and terminates.

---

### `MNT-10` — Refactor recursive `play_game()` replay into an iterative loop
- **ID:** `MNT-10` | **Group:** `Maintenance` | **Labels:** `tech`, `bug`
- **Priority:** `P2` | **Size:** `XS` | **Status:** `Backlog`
- **Proposed By:** `Engineer` | **Lead Role:** `Engineer`
- **Dependencies:** `MNT-09` | **CODEOWNERS:** Yes (if adding tests under `/tests/acceptance/`)

**Why It Matters (Evidence):**
`guess.py:35-38` calls `play_game()` recursively when `play_again in ['yes', 'y']`. Playing enough consecutive rounds exceeds Python's recursion limit (`RecursionError`). Replacing recursion with an iterative loop preserves behavior with `O(1)` stack depth.

**Draft ATDD Acceptance Criteria:**
- **Given** a player replays consecutively for `1,100` rounds (exceeding default `sys.getrecursionlimit()` of `1000`), **when** the player finishes and enters `"no"`, **then** all rounds complete with reset attempt counters and no `RecursionError`, and all locked `MNT-09` replay tests remain green.

---

### `MNT-11` — Validate out-of-range guesses (`1–100`) without penalizing attempts *(PO framing call)*
- **ID:** `MNT-11` | **Group:** `Maintenance` | **Labels:** `bug`, `test`
- **Priority:** `P2` | **Size:** `S` | **Status:** `Backlog`
- **Proposed By:** `QA Tester`, `Engineer` | **Lead Role:** `Engineer`
- **Dependencies:** `MNT-04` | **CODEOWNERS:** Yes (`/tests/acceptance/`)

**Why It Matters (Evidence):**
`guess.py:13` tells the player `"I'm thinking of a number between 1 and 100."`, yet `guess.py:26-29` accepts `0`, `101`, or `9999`, increments `attempts`, and prints `"Too low!"`/`"Too high!"`. *(Deduped QA #4 + Engineer #3. **PO call:** currently grouped as `Maintenance`/`bug` because it contradicts the existing prompt; reclassify to `New Development`/`feature` if out-of-range guesses were previously considered acceptable.)*

**Draft ATDD Acceptance Criteria:**
- **Given** a secret of `50` and range `1–100`, **when** the player enters `0` or `101`, **then** the game warns that the guess must be between `1` and `100` and does **not** increment `attempts`.
- **Given** the same game, **when** the player enters boundary values `1` and `100`, **then** both are accepted as valid guesses and increment `attempts` normally.

---

### `MNT-12` — Lightweight ADR: game-engine API contract & state model
- **ID:** `MNT-12` | **Group:** `Maintenance` | **Labels:** `docs`, `tech`
- **Priority:** `P2` | **Size:** `XS` | **Status:** `Backlog`
- **Proposed By:** `Architect` | **Lead Role:** `Architect`
- **Dependencies:** None | **CODEOWNERS:** No

**Why It Matters (Evidence):**
Per ATDD Step 0 (`features/acceptance-driven-dev/atdd-loop.md`), decoupling (`MNT-13`) and configurable difficulty (`DEV-01`) need a minimal, locked public contract first: module path, pure function signatures, error/validation types, and RNG injection strategy.

**Draft ATDD Acceptance Criteria:**
- **Given** `docs/adr/001-game-engine-contract.md` (or agreed location under `docs/`), **when** reviewed by `Engineer` and `QA Tester`, **then** it defines public function signatures, validation outcomes (invalid vs. out-of-range vs. low/high/correct), backward compatibility for `guess.check_guess` / `guess.play_game`, and how RNG/I/O are injected for deterministic tests.

---

### `MNT-13` — Decouple core game logic from CLI I/O (`input`/`print`/`random`)
- **ID:** `MNT-13` | **Group:** `Maintenance` | **Labels:** `tech`, `test`
- **Priority:** `P2` | **Size:** `S` | **Status:** `Backlog`
- **Proposed By:** `Engineer` | **Lead Role:** `Engineer`
- **Dependencies:** `MNT-04`, `MNT-08`, `MNT-10`, `MNT-11`, `MNT-12` *(completing prior `guess.py` fixes avoids repeated edits/rework)* | **CODEOWNERS:** Yes (if adding tests under `/tests/acceptance/`)

**Why It Matters (Evidence):**
Currently `play_game()` (`guess.py:11-40`) interleaves `random.randint`, `input`, `print`, validation, and control flow in one function, forcing tests to monkeypatch `builtins.input`, `builtins.print`, and `random.randint`. Separating pure logic from CLI I/O unlocks clean tests and makes `DEV-01`/`DEV-02` straightforward.

**Draft ATDD Acceptance Criteria:**
- **Given** the contract locked in `MNT-12`, **when** core guessing/validation/round logic is invoked directly in acceptance tests without patching `builtins.input` or `builtins.print`, **then** all outcomes behave identically to the CLI entrypoint (`python guess.py`), and all pre-existing acceptance tests pass unchanged.

---

### `MNT-14` — Rewrite `README.md` to showcase the game, AI dev team & ATDD workflow
- **ID:** `MNT-14` | **Group:** `Maintenance` | **Labels:** `docs`, `devex`
- **Priority:** `P1` | **Size:** `S` | **Status:** `Backlog`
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

## New Development Backlog

### `DEV-01` — Configurable difficulty / range & optional max-attempts limit
- **ID:** `DEV-01` | **Group:** `New Development` | **Labels:** `feature`, `test`
- **Priority:** `P3` | **Size:** `M` | **Status:** `Backlog`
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
Right now replays discard all session context (`guess.py:17,38`). Tracking lightweight in-memory session stats (rounds played, wins, best/fewest attempts, current streak) displayed on exit motivates replay without adding persistence files or external dependencies. *Marked **Needs PO Shaping** to confirm exact stats and whether stats are shown per-round, on exit, or both.*

**Draft ATDD Acceptance Criteria:**
- **Given** a player plays 2+ rounds in one session and wins in `5` attempts then `3` attempts, **when** the player chooses not to replay, **then** the session summary accurately displays rounds played (`2`), wins (`2`), best score (`3`), and current streak (`2`).
- **Shortcut audit:** Confirm a loss (once `DEV-01` exists) resets the active win streak without overwriting the session's best winning attempt count.

---

### `DEV-03` — Web-based UI (play online) *(Needs PO Shaping)*
- **ID:** `DEV-03` | **Group:** `New Development` | **Labels:** `feature`, `ui`
- **Priority:** `P3` | **Size:** `M` | **Status:** `Backlog` *(Needs PO Shaping)*
- **Proposed By:** `PO` | **Lead Role:** `Architect` / `Engineer`
- **Dependencies:** `MNT-06`, `MNT-12`, `MNT-13` *(`MNT-06` CI secret scan required before leaving spike/shaping; optionally consumes `DEV-05` logo & `DEV-04` leaderboard)* | **CODEOWNERS:** Yes (`/tests/acceptance/`)

**Why It Matters (Evidence):**
Currently the game is a local CLI script (`guess.py`). Providing a browser-playable UI removes the Python installation barrier and enables sharing via a URL. **PO shaping points:** hosting/stack choice (e.g., static HTML/JS + client logic vs. Python backend API / FastAPI / Flask + hosting target), mobile responsiveness, and whether `DEV-05` logo and `DEV-04` leaderboard ship in v1.

**Draft ATDD Acceptance Criteria:**
- **Given** the game is served at its configured URL (or local test server), **when** a player enters invalid, out-of-range, too-low, too-high, and winning guesses via the browser UI, **then** feedback and attempt count match the core engine contract (`MNT-12`), the secret number is never exposed in client-visible HTML/JSON/logs (if server-backed), and the player can start a new round without reloading the page.

---

### `DEV-04` — Hi-score list (leaderboard) *(Needs PO Shaping)*
- **ID:** `DEV-04` | **Group:** `New Development` | **Labels:** `feature`, `tech`, `test`
- **Priority:** `P3` | **Size:** `M` | **Status:** `Backlog` *(Needs PO Shaping)*
- **Proposed By:** `PO` | **Lead Role:** `Engineer`
- **Dependencies:** `MNT-06`, `MNT-12`, `MNT-13` *(`MNT-06` CI secret scan required before leaving spike/shaping; relates to `DEV-02` session stats & `DEV-03` Web UI)* | **CODEOWNERS:** Yes (`/tests/acceptance/`)

**Why It Matters (Evidence):**
Players currently have no persistent record of best runs across sessions (`guess.py:17,38`). A leaderboard storing player name and score (fewest attempts, plus optional difficulty/timestamp) rewards replayability. **PO shaping points:** persistence model (local JSON/SQLite file vs. backend DB for `DEV-03` online play), tie-breaking rule (e.g., earliest timestamp vs. alphabetical), max entries shown (e.g., top 10), and privacy/moderation/name validation (length limits, control-char/XSS sanitization, profanity handling).

**Draft ATDD Acceptance Criteria:**
- **Given** a winning round with player name and attempt count, **when** the score is submitted, **then** it is persisted across restarts, ranked according to the locked tie-breaking rule, and displayed in the leaderboard.
- **Given** an invalid or unsafe player name (empty, oversized, control characters, or HTML/script payload), **when** submitted, **then** it is rejected or safely escaped without corrupting storage or executing markup.
- **Shortcut audit:** Verify saving scores for different difficulty tiers (if `DEV-01` is enabled) does not mix incompatible ranges in the same ranking, and that corrupt/missing local storage initializes cleanly.

---

### `DEV-05` — Game logo & brand asset *(Needs PO Shaping)*
- **ID:** `DEV-05` | **Group:** `New Development` | **Labels:** `design`, `feature`
- **Priority:** `P3` | **Size:** `S` | **Status:** `Backlog` *(Needs PO Shaping)*
- **Proposed By:** `PO` | **Lead Role:** `Architect` *(flag `image-generator` or human designer review)*
- **Dependencies:** None *(feeds into `DEV-03` Web UI)* | **CODEOWNERS:** No

**Why It Matters (Evidence):**
A consistent logo and brand kit prepares the game for the Web UI (`DEV-03`), `README.md` banner, promo materials, and social media (SoMe). **PO shaping points:** visual style/tone, color palette, primary deliverables (vector `SVG` master + transparent `PNG`s, square avatar `1:1`, favicon, and `16:9` / `1200×630` OpenGraph/SoMe banner), and whether drafts come from `image-generator` or a human designer review.

**Draft ATDD Acceptance Criteria:**
- **Given** approved creative direction from the PO, **when** brand assets are added under an agreed repo path (e.g., `docs/brand/` or `assets/`), **then** deliverables include documented aspect ratios/formats (SVG/PNG, favicon, SoMe banner), light/dark background legibility check, and licensing/attribution notes confirming ownership for public/SoMe use.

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

## Suggested Release Slices

*(Non-binding proposal — Product Owner decides final ordering.)*

| Slice | Target Items | Goal |
| :--- | :--- | :--- |
| **Release 1 — Baseline Safety & Test Net** *(Approved — 3 Waves)* | **Wave 1 (parallel):** `MNT-14` *(top priority)*, `MNT-01`, `MNT-02` *(coord w/ `MNT-14` on `README.md`)*, `MNT-05`, `MNT-12`<br>**Wave 2 (serial on `test_guess.py`):** `MNT-03` + `MNT-09` *(unit tests in `test_guess.py`, NOT `tests/acceptance/`, because `acceptance-check.yml` enforces red-on-base!)*<br>**Wave 3 (serial on `guess.py` / `python-tests.yml`):** `MNT-04` *(only `guess.py` edit in R1; true red-on-base in `tests/acceptance/`)* → `MNT-07` *(closeout `--fail-under=<N>` from measured R1 baseline)* | Rewrite `README.md` to showcase the project/AI team, audit git history, align local/CI devex, harden workflows, lock game-engine ADR, cover baseline `check_guess()` & replay, fix Unicode `isdigit()` (`"²"`) bug via true ATDD red-on-base, and lock the CI coverage floor. |
| **Release 2 — Hardening & Clean Architecture** | `MNT-06`, `MNT-08`, `MNT-10`, `MNT-11`, `MNT-13` | Add CI secret scanning, fix Windows `cp1252` stdout boundary, refactor recursive replay to iterative loop, enforce `1–100` range validation, and decouple core logic behind `MNT-12` ADR. |
| **Release 3 — Core Product Enhancements & Discovery** | `DEV-01`, `DEV-02`, `DEV-05`, `DEV-06`, `DEV-07`, `DEV-08` | Deliver configurable difficulty / max-attempts and session stats; create brand assets (`DEV-05`, incl. `.ico` export for `DEV-09`) in parallel with time-boxed feasibility spikes for Roblox (`DEV-06`), Multiplayer (`DEV-07`), and Android (`DEV-08`). |
| **Release 4 — Distribution, Online Experience & Persistence** | `DEV-03`, `DEV-04`, `DEV-09` | Ship standalone PC executable (`DEV-09`, using `MNT-08`/`MNT-10` + `DEV-05` `.ico`), browser-playable Web UI (`DEV-03`, using `MNT-12`/`MNT-13` engine + `DEV-05` logo), and persistent hi-score leaderboard (`DEV-04`), informed by `DEV-07`/`DEV-08` spike findings. |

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
2. Write the detailed card with exact `file:line` evidence and black-box **Given / When / Then** draft acceptance criteria.
3. Promote to `Ready` only after the ATDD contract and acceptance criteria are locked per [`features/acceptance-driven-dev/atdd-loop.md`](../features/acceptance-driven-dev/atdd-loop.md) — no waivers.
