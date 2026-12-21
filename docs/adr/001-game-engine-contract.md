# ADR-001: Game-Engine API Contract & State Model

- **Status:** `Proposed`
- **Date:** `2026-12-21`
- **Backlog Item:** [`MNT-12`](../backlog.md#mnt-12--lightweight-adr-game-engine-api-contract--state-model)
- **Baseline Commit:** `03f843c`
- **Process Policy:** ATDD-only (no waivers) — see [`features/acceptance-driven-dev/atdd-loop.md`](../../features/acceptance-driven-dev/atdd-loop.md)

---

## 1. Context

`guess.py` currently combines pure game logic, input validation, randomness, recursion, and terminal I/O inside a single function (`play_game()`, lines 11–40). Only `check_guess(secret_number, guess)` (lines 3–9) is callable without monkeypatching `builtins.input`, `builtins.print`, or `random.randint`.

Upcoming work depends on a clean, minimal contract:

- **`MNT-13`** — decouple core game logic from CLI I/O.
- **`DEV-01`** — configurable difficulty, dynamic range (`min_val`/`max_val`), and optional `max_attempts`.
- **`DEV-02`** — session score and win-streak tracking across replays.
- **`DEV-03`** — Web UI consuming the same core rules without terminal I/O.
- **`DEV-04`** — hi-score leaderboard recording attempts and difficulty tier.
- **`DEV-06`–`DEV-08`** — feasibility spikes (Roblox, Multiplayer, Android) needing a clear boundary between game rules and platform adapters.

## 2. Locked Decision — `check_guess()` Invariant

These rules are **locked** and MUST NOT be broken by any refactoring or platform fix:

1. **Exact return strings:** `check_guess(secret_number, guess)` MUST continue to return:
   - `"🔻 Too low!"` when `guess < secret_number`
   - `"🔺 Too high!"` when `guess > secret_number`
   - `"Correct!"` when `guess == secret_number`
   *(Locked by `MNT-03` direct unit tests.)*
2. **Pure comparison:** `check_guess()` takes numeric arguments and returns a string without reading globals, mutating state, or performing I/O.
3. **Encoding safety at the CLI boundary only:** Windows non-UTF-8 emoji safety (`MNT-08`, e.g., `PYTHONIOENCODING=cp1252`) MUST be handled at the **CLI stdout boundary** (`sys.stdout.reconfigure(...)` with a safe print fallback when reconfiguration is unavailable or raises). Emojis MUST **never** be stripped from `check_guess()` return values.

## 3. Proposed Pure Game-Engine Contract

The engine uses **Python 3.12 stdlib only** (no external dependencies) and lives in `guess.py` (or a sibling module such as `engine.py` re-exported from `guess.py` if `MNT-13` chooses to split files—`guess.check_guess` and `guess.play_game` remain backward-compatible public entrypoints).

### Sequencing Note

`MNT-13` MUST wait for **`MNT-04`**, **`MNT-08`**, **`MNT-10`**, and **`MNT-11`** to merge first so that `guess.py` is not edited repeatedly under conflicting diffs or reworked mid-flight.

### 3.1 Data Structures

```python
from collections.abc import Callable
from dataclasses import dataclass
from typing import Literal

GuessStatus = Literal["invalid", "out_of_range", "too_low", "too_high", "correct"]

@dataclass(frozen=True)
class GameConfig:
    min_val: int = 1
    max_val: int = 100
    max_attempts: int | None = None  # None = unlimited (default)

@dataclass
class RoundState:
    secret_number: int
    config: GameConfig = GameConfig()
    attempts: int = 0
    finished: bool = False
    won: bool = False

@dataclass(frozen=True)
class GuessResult:
    status: GuessStatus
    message: str           # e.g., check_guess() output for in-range guesses
    guess: int | None      # parsed int when valid & in-range; else None
    attempts: int          # unchanged for invalid / out_of_range
    round_over: bool       # True on "correct" or when max_attempts is reached
    won: bool              # True only when status == "correct"
```

*Lightweight note:* Plain `dict` equivalents are acceptable if preferred during `MNT-13` implementation, provided the field names and semantics above stay consistent.

### 3.2 Pure Functions & RNG Injection

1. **`parse_guess(raw: str, min_val: int = 1, max_val: int = 100) -> tuple[int | None, Literal["ok", "invalid", "out_of_range"]]`**
   - Strips surrounding whitespace (`raw.strip()`).
   - Accepts **ASCII digits only** (`s.isascii() and s.isdigit()`), fixing Unicode superscript/non-ASCII inputs like `"²"` (`MNT-04`).
   - Rejects empty strings, whitespace-only, decimals, and negative numbers as `"invalid"` (or non-integer text).
   - Parses `int(s)` and enforces `min_val <= value <= max_val`; otherwise returns `(None, "out_of_range")` (`MNT-11`).
   - Does **not** touch `input()`, `print()`, or attempt counters.

2. **`new_round(config: GameConfig = GameConfig(), rng: Callable[[int, int], int] = random.randint) -> RoundState`**
   - Validates `config.min_val <= config.max_val` (and `max_attempts >= 1` when not `None`).
   - Generates `secret_number = rng(config.min_val, config.max_val)` via the injected `rng` callable for deterministic testing.
   - Initializes `attempts=0`, `finished=False`, `won=False`.

3. **`submit_guess(state: RoundState, raw: str) -> GuessResult`**
   - Rejects calls cleanly if `state.finished` is already `True` (or returns terminal outcome without incrementing `attempts`).
   - Calls `parse_guess(raw, state.config.min_val, state.config.max_val)`.
   - On `"invalid"` or `"out_of_range"`: does **not** increment `state.attempts`; returns `GuessResult` with `round_over=False`, `won=False`.
   - On `"ok"`: increments `state.attempts += 1`, calls `check_guess(state.secret_number, value)` to produce the canonical message (`"🔻 Too low!"`, `"🔺 Too high!"`, or `"Correct!"`).
   - Marks `state.finished = True` and `state.won = True` when `status == "correct"`.
   - When `state.config.max_attempts is not None` and `state.attempts >= state.config.max_attempts` and not won: marks `state.finished = True`, `state.won = False` (`round_over=True`).

4. **Thin CLI adapter (`play_game()`)**
   - Uses an **iterative loop** (never recursive, per `MNT-10`).
   - Owns all `input()` prompts, replay parsing (`strip().lower()` accepting `"yes"`/`"y"`), stdout formatting, and Windows `cp1252` emoji safety (`MNT-08`).
   - Keeps `secret_number` out of any client-visible payload when adapted for `DEV-03` (Web UI) or `DEV-07` (Multiplayer).

## 4. Consequences

- **Positive:**
  - Core validation, attempt counting, and win/loss rules become directly testable without monkeypatching `builtins.input`, `builtins.print`, or `random.randint`.
  - Backward compatible with `guess.check_guess()` and `guess.play_game()`.
  - Supports `DEV-01` (range/attempt caps), `DEV-02` (session stats from `RoundState`), `DEV-03`/`DEV-04` (structured outcomes for web/leaderboard), and `DEV-06`–`DEV-08` spikes (reusable rule spec).
- **Trade-offs:**
  - Slightly more code than a single 40-line script, mitigated by keeping everything stdlib-only with flat dataclasses and 3 pure functions.
  - `MNT-13` waits behind `MNT-04`, `MNT-08`, `MNT-10`, and `MNT-11` before refactoring.

## 5. Alternatives Considered

| Option | Decision | Reason |
| :--- | :--- | :--- |
| **Keep everything inside `play_game()`** | Rejected | Forces every test to monkeypatch `input`/`print`/`random`, blocks reuse in `DEV-03` (Web UI) and `DEV-04` (leaderboard), and mixes encoding/UI bugs with game rules. |
| **Full event bus / framework / OOP hierarchy** | Rejected | Over-engineered for a small Python CLI game; violates minimal-scope guardrails. |
| **Strip emojis from `check_guess()` for Windows `cp1252`** | Rejected | Breaks the `MNT-03` contract and degrades UTF-8 terminals; CLI stdout boundary is the right layer. |
| **Thin CLI wrapper over 3 pure functions + dataclasses (Chosen)** | **Proposed** | Smallest surface that decouples I/O, supports RNG injection, and scales cleanly to `DEV-01`–`DEV-04` and spikes. |

## 6. ATDD Verification Note

This is a **docs-only** ADR (`MNT-12`). No production code or test files are modified in this change.

**Checklist verification (for `Engineer` and `QA Tester` review):**
- [ ] Exact `check_guess()` return strings (`"🔻 Too low!"`, `"🔺 Too high!"`, `"Correct!"`) explicitly locked.
- [ ] Windows `cp1252` emoji safety assigned exclusively to the CLI stdout boundary.
- [ ] Pure parsing/validation covers ASCII digits only and dynamic `min_val`/`max_val`.
- [ ] Round state, outcomes, and RNG injection are decoupled from `input()`/`print()`.
- [ ] Dependency order noted: `MNT-13` waits for `MNT-04`, `MNT-08`, `MNT-10`, and `MNT-11`.
- [ ] Backward compatibility preserved for `guess.check_guess` and `guess.play_game`.

Subsequent code items (`MNT-13`, `DEV-01`, etc.) will lock black-box acceptance tests under `tests/acceptance/` following the full 6-step ATDD loop.
