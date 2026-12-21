# Architecture

Concise overview of **NumberGuessingGame**'s runtime architecture after `MNT-13` (engine/CLI decoupling) and `MNT-34` (dedicated post-finish `"round_over"` status).

---

## 1. Overview

`NumberGuessingGame` is a single-file, **stdlib-only Python 3.12** application in [`guess.py`](../guess.py). It separates a **pure game engine** (immutable config, round state, validation, comparison, and RNG injection) from a **thin CLI adapter** that owns terminal I/O and encoding safety.

Keeping both layers inside `guess.py` preserves backward compatibility for direct callers (`guess.check_guess`, `guess.play_game`) with zero external dependencies and no build step.

---

## 2. Module & Layer Boundaries

All components live in [`guess.py`](../guess.py):

| Layer | Symbol | Lines | Responsibility & Boundary |
| :--- | :--- | :--- | :--- |
| **Data structures** | `GuessStatus` | `7` | `Literal["invalid", "out_of_range", "too_low", "too_high", "correct", "round_over"]` — canonical result status union returned by `submit_guess()`. |
| **Data structures** | `GameConfig` | `10–20` | Frozen dataclass (`min_val=1`, `max_val=100`, `max_attempts=None`). Validates `min_val <= max_val` and `max_attempts >= 1` (when set) in `__post_init__()`, raising `ValueError`. |
| **Data structures** | `RoundState` | `23–29` | Mutable dataclass holding `secret_number`, `config`, `attempts=0`, `finished=False`, and `won=False`. |
| **Data structures** | `GuessResult` | `32–39` | Frozen dataclass returned for every guess: `status`, `message`, `guess`, `attempts`, `round_over`, `won`. |
| **Pure engine** | `check_guess(secret_number, guess)` | `42–48` | Locked comparison helper returning exact strings (`"🔻 Too low!"`, `"🔺 Too high!"`, `"Correct!"`). No globals, state mutation, or I/O. |
| **Pure engine** | `parse_guess(raw, min_val=1, max_val=100)` | `51–62` | Strips whitespace, accepts ASCII digits only (`isascii()` and `isdigit()`), enforces inclusive range, returns `(value, "ok")`, `(None, "invalid")`, or `(None, "out_of_range")`. |
| **Pure engine** | `new_round(config=None, rng=None)` | `65–72` | Defaults to `GameConfig()` and `random.randint`, generates `secret_number`, and returns a fresh `RoundState`. |
| **Pure engine** | `submit_guess(state, raw)` | `75–136` | Guards finished rounds, parses input, increments `attempts` only for valid in-range guesses, updates `finished`/`won`, and returns a `GuessResult`. |
| **CLI adapter** | `play_game()` | `139–168` | Configures `cp1252`-safe stdout, runs an iterative outer replay loop (`yes`/`y`) and inner guess loop (`while not state.finished`), calls `new_round()` and `submit_guess()`, and owns all `input()`/`print()` calls. |
| **CLI entrypoint** | `if __name__ == "__main__":` | `171–172` | Invokes `play_game()` when executed as a script. |

---

## 3. State & Validation Flow

```mermaid
flowchart TD
    A["submit_guess(state, raw)"] --> B{"state.finished?"}
    B -- Yes --> R["status='round_over' (attempts unchanged, round_over=True, won=state.won)"]
    B -- No --> C["parse_guess(raw, min_val, max_val)"]
    C -- invalid --> I["status='invalid' (attempts unchanged)"]
    C -- out_of_range --> O["status='out_of_range' (attempts unchanged)"]
    C -- ok --> D["state.attempts += 1; check_guess(secret, value)"]
    D -- "Correct!" --> W["finished=True, won=True, status='correct', round_over=True"]
    D -- "Too low / Too high" --> E{"max_attempts reached?"}
    E -- No --> L1["status='too_low' | 'too_high', round_over=False, won=False"]
    E -- Yes --> L2["finished=True, won=False, status='too_low' | 'too_high', round_over=True"]
```

| `GuessStatus` | Condition | `attempts` | `round_over` | `won` |
| :--- | :--- | :--- | :--- | :--- |
| `"invalid"` | Non-ASCII, non-digit, empty, negative, or decimal input | Unchanged | `False` | `False` |
| `"out_of_range"` | ASCII integer outside `[min_val, max_val]` | Unchanged | `False` | `False` |
| `"too_low"` | Valid integer `< secret_number` | `+1` | `True` only if `max_attempts` reached | `False` |
| `"too_high"` | Valid integer `> secret_number` | `+1` | `True` only if `max_attempts` reached | `False` |
| `"correct"` | Valid integer `== secret_number` | `+1` | `True` | `True` |
| `"round_over"` | Any `submit_guess()` call after `state.finished` is `True` (won or lost) | Unchanged | `True` | `state.won` |

---

## 4. Test Seams

- **Deterministic `rng` injection:** `new_round(config, rng=...)` accepts any `(min_val, max_val) -> int` callable so [`tests/acceptance/test_game_engine.py`](../tests/acceptance/test_game_engine.py) can test engine rules directly without monkeypatching `random.randint`, `input()`, or `print()`.
- **Unmocked CLI subprocess smoke check:** `TestGamePlay.test_cli_entrypoint_smoke` in [`test_guess.py`](../test_guess.py) runs `python -X utf8 guess.py` end-to-end via `subprocess.run` to verify the real CLI entrypoint, prompts, win flow, and exit code.
- **Windows `cp1252` stdout boundary:** `play_game()` guards `sys.stdout.reconfigure(errors="replace")` at the CLI boundary while keeping emojis intact in `check_guess()`. [`tests/acceptance/test_windows_encoding.py`](../tests/acceptance/test_windows_encoding.py) exercises `guess.py` with `PYTHONIOENCODING=cp1252` and `PYTHONUTF8=0`.

---

## 5. Related Docs & Future Evolution

- [`docs/adr/001-game-engine-contract.md`](./adr/001-game-engine-contract.md) — Accepted engine API contract, locked `check_guess()` strings, and `MNT-34` post-finish status decision.
- [`docs/test-strategy.md`](./test-strategy.md) — Test layers (`tests/acceptance/` vs. `test_*.py`), coverage floor, and manual smoke check.
- [`docs/backlog.md`](./backlog.md) — Future evolution paths building on this boundary:
  - **Option A (`DEV-03`):** Static HTML/CSS/JS Web UI hosted on GitHub Pages (client-side port of the same rules).
  - **Option B (`DEV-10`):** Server-backed Web UI and shared online leaderboard (keeps `secret_number` strictly server-side behind a thin transport adapter).
