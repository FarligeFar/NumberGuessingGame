# ADR-001: Game-Engine API Contract & State Model

- **Status:** `Accepted`
- **Date:** `2026-12-21`
- **Backlog Item:** [`MNT-12`](../backlog.md#mnt-12--lightweight-adr-game-engine-api-contract--state-model)
- **Baseline Commit:** `fb30a35` (`main`, post-PR #18)
- **Implementation Status:** `MNT-13` is merged and live on `main` (`6f750fd`, PR #17); synced via `MNT-35`.
- **Process Policy:** ATDD-only (no waivers) — see [`features/acceptance-driven-dev/atdd-loop.md`](../../features/acceptance-driven-dev/atdd-loop.md)

---

## 1. Context

As implemented in `MNT-13` (`6f750fd`), `guess.py` separates pure game logic, input validation, randomness, and round state from terminal I/O. `check_guess(secret_number, guess)` lives at lines 42–48 and `play_game()` is a thin iterative CLI adapter at lines 139–168.

Upcoming work builds on this contract:

- **`MNT-13`** — *(merged on `main`, `6f750fd`)* decoupled core game logic from CLI I/O.
- **`MNT-34`** — replace overloaded post-finish `status="invalid"` on lost finished rounds with `"round_over"`.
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
3. **Encoding safety at the CLI boundary only:** Windows non-UTF-8 emoji safety (`MNT-08`, e.g., `PYTHONIOENCODING=cp1252`) MUST be handled at the **CLI stdout boundary** (`sys.stdout.reconfigure(errors="replace")` guarded by `hasattr(sys.stdout, "reconfigure")` and `try`/`except (AttributeError, OSError, ValueError)` in `play_game()`, lines 140–144). Emojis MUST **never** be stripped from `check_guess()` return values.

## 3. Pure Game-Engine Contract

The engine uses **Python 3.12 stdlib only** (no external dependencies) and lives in `guess.py`, keeping `guess.check_guess` and `guess.play_game` as backward-compatible public entrypoints.

### Sequencing Note

`MNT-13` waited for **`MNT-04`**, **`MNT-08`**, **`MNT-10`**, and **`MNT-11`** to merge first and is now merged on `main` (`6f750fd`).

### 3.1 Data Structures

```python
from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Literal

GuessStatus = Literal["invalid", "out_of_range", "too_low", "too_high", "correct"]

@dataclass(frozen=True)
class GameConfig:
    min_val: int = 1
    max_val: int = 100
    max_attempts: int | None = None  # None = unlimited (default)

    def __post_init__(self) -> None:
        if self.min_val > self.max_val:
            raise ValueError("min_val must be less than or equal to max_val")
        if self.max_attempts is not None and self.max_attempts < 1:
            raise ValueError("max_attempts must be at least 1 when specified")

@dataclass
class RoundState:
    secret_number: int
    config: GameConfig = field(default_factory=GameConfig)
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

*Note:* Validation of `min_val <= max_val` and `max_attempts >= 1` (when not `None`) lives in `GameConfig.__post_init__()` (lines 16–20), raising `ValueError`. `RoundState.config` uses `field(default_factory=GameConfig)` (line 26).

### 3.2 Pure Functions & RNG Injection

1. **`parse_guess(raw: str, min_val: int = 1, max_val: int = 100) -> tuple[int | None, Literal["ok", "invalid", "out_of_range"]]`** *(lines 51–62)*
   - Strips surrounding whitespace (`raw.strip()`).
   - Accepts **ASCII digits only** (`stripped.isascii() and stripped.isdigit()`), fixing Unicode superscript/non-ASCII inputs like `"²"` (`MNT-04`).
   - Rejects empty strings, whitespace-only, decimals, and negative numbers as `(None, "invalid")`.
   - Parses `int(stripped)` and enforces `min_val <= value <= max_val`; otherwise returns `(None, "out_of_range")` (`MNT-11`).
   - Returns `(value, "ok")` when valid and in range. Does **not** touch `input()`, `print()`, or attempt counters.

2. **`new_round(config: GameConfig | None = None, rng: Callable[[int, int], int] | None = None) -> RoundState`** *(lines 65–72)*
   - Defaults `config` to `GameConfig()` when `None` (which validates `min_val <= max_val` and `max_attempts >= 1` via `GameConfig.__post_init__()`).
   - Defaults `rng` to `random.randint` when `None`.
   - Generates `secret_number = generator(cfg.min_val, cfg.max_val)` via the injected `rng` callable for deterministic testing.
   - Returns `RoundState(secret_number=secret_number, config=cfg)` (with `attempts=0`, `finished=False`, `won=False`).

3. **`submit_guess(state: RoundState, raw: str) -> GuessResult`** *(lines 75–136)*
   - When `state.finished` is already `True`: does not increment `attempts`; returns `GuessResult(status="correct" if state.won else "invalid", message="Round is already over.", guess=None, attempts=state.attempts, round_over=True, won=state.won)`. *(Follow-up: `MNT-34` will replace the overloaded post-finish `status="invalid"` on lost finished rounds with `"round_over"`.)*
   - Calls `parse_guess(raw, state.config.min_val, state.config.max_val)`.
   - On `"invalid"`: does **not** increment `state.attempts`; returns `GuessResult(status="invalid", message="❌ Please enter a valid number.", guess=None, attempts=state.attempts, round_over=False, won=False)`.
   - On `"out_of_range"`: does **not** increment `state.attempts`; returns `GuessResult(status="out_of_range", message=f"⚠️ Please enter a number between {state.config.min_val} and {state.config.max_val}.", guess=None, attempts=state.attempts, round_over=False, won=False)`.
   - On `"ok"`: increments `state.attempts += 1`, calls `check_guess(state.secret_number, value)` to produce the canonical message (`"🔻 Too low!"`, `"🔺 Too high!"`, or `"Correct!"`).
   - Marks `state.finished = True` and `state.won = True` when `message == "Correct!"`, returning `status="correct"`, `round_over=True`, `won=True`.
   - Otherwise sets `status` to `"too_low"` or `"too_high"`. When `state.config.max_attempts is not None` and `state.attempts >= state.config.max_attempts`: marks `state.finished = True`, `state.won = False`, returning `round_over=True`, `won=False`.

4. **Thin CLI adapter (`play_game()`)** *(lines 139–168)*
   - Configures Windows `cp1252` emoji safety at the stdout boundary using `sys.stdout.reconfigure(errors="replace")` (guarded by `hasattr` and `try`/`except (AttributeError, OSError, ValueError)`).
   - Uses an **iterative loop** (outer `while True:` for replays, inner `while not state.finished:` for guesses; never recursive, per `MNT-10`).
   - Calls `new_round(config)` and `submit_guess(state, guess_input)`, owns all `input()` prompts, replay parsing (`strip().lower()` accepting `['yes', 'y']`), and stdout formatting.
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
| **Thin CLI wrapper over 3 pure functions + dataclasses (Chosen)** | **Accepted** | Smallest surface that decouples I/O, supports RNG injection, and scales cleanly to `DEV-01`–`DEV-04` and spikes. |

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
