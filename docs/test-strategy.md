# Test Strategy

Concise guide to choosing the right test layer, checking coverage, following repo test patterns, and running a quick manual smoke check in **NumberGuessingGame**.

---

## 1. When to Use Which Test Layer

Use the canonical `Test Target` labels from `MNT-16` on backlog cards and PRs:

| Test Target | Where It Lives | When to Use It |
| :--- | :--- | :--- |
| `` `tests/acceptance/` (red-on-base) `` | [`tests/acceptance/`](../tests/acceptance/) | **ATDD Step 1** black-box tests for **new behavior or bug fixes**. Must fail on the base commit and pass on the PR branch (enforced by [`acceptance-check.yml`](../.github/workflows/acceptance-check.yml)). Keep `tests/acceptance/` **package-less** (no `__init__.py`) and note it is protected by [`CODEOWNERS`](../.github/CODEOWNERS). See [`atdd-loop.md`](../features/acceptance-driven-dev/atdd-loop.md). |
| `` `test_*.py` (characterization) `` | [`test_guess.py`](../test_guess.py) (root-level `test_*.py`) | Unit tests and unmocked CLI subprocess smoke tests for **already-working behavior**. Put these here—never in `tests/acceptance/`—to avoid green-on-base failures in `acceptance-check.yml`. |
| `` `doc/spike checklist` `` | PR review / [`pr-checklist.md`](../playbooks/pr-checklist.md) | Docs, process, workflow, and feasibility spike items verified by review checklist rather than automated unittest assertions. |

> **Rule of thumb:** If the test should **fail on `main` today**, it belongs in `` `tests/acceptance/` (red-on-base) ``. If it should **pass on `main` today**, it belongs in `` `test_*.py` (characterization) ``.

---

## 2. Coverage & `htmlcov/`

[`python-tests.yml`](../.github/workflows/python-tests.yml) runs `unittest` with `coverage` on every PR and enforces a **`--fail-under=90`** floor (currently **`92%`** total).

### Run locally

```bash
coverage run -m unittest discover -v && coverage report -m && coverage html
```

Open `htmlcov/index.html` in a browser to inspect line-by-line coverage. *(If `coverage` is not installed locally, use the stdlib fallback: `python -m unittest discover -v`.)*

### Download `htmlcov/` from GitHub Actions

1. Open the PR's **Checks** tab and select the **`Python Tests`** workflow run ([`python-tests.yml`](../.github/workflows/python-tests.yml)).
2. Under **Artifacts**, download **`coverage-report`**.
3. Unzip it and open `index.html` (from `htmlcov/`) in your browser.

---

## 3. Runtime Test Patterns

- **Unmocked CLI subprocess smoke test (`MNT-27`):** `TestGamePlay.test_cli_entrypoint_smoke` in [`test_guess.py`](../test_guess.py) invokes `python -X utf8 guess.py` via `subprocess.run`, sweeps `1..100` followed by `no`, and asserts exit code `0`, empty `stderr`, welcome message, `"Correct!"`, and clean exit.
- **Windows `cp1252` encoding check (`MNT-08`):** `TestWindowsCp1252EncodingSafety` in [`tests/acceptance/test_windows_encoding.py`](../tests/acceptance/test_windows_encoding.py) runs `guess.py` with `PYTHONIOENCODING=cp1252` and `PYTHONUTF8=0` to verify no `UnicodeEncodeError` occurs on non-UTF-8 Windows consoles while keeping emojis in `check_guess()`.
- **Pure engine direct testing with injected `rng` (`MNT-13`):** [`tests/acceptance/test_game_engine.py`](../tests/acceptance/test_game_engine.py) imports `GameConfig`, `RoundState`, `GuessResult`, `parse_guess`, `new_round`, and `submit_guess` (per [`ADR-001`](./adr/001-game-engine-contract.md)) and passes a deterministic `rng=` callable (e.g., `rng=lambda _lo, _hi: 50`) for fast, I/O-free assertions.

---

## 4. 4-Bullet Manual Smoke Check

For a quick human sanity check, run `python guess.py` and verify:

- **Invalid & out-of-range inputs:** Entering `abc` or `101` prints a clear warning and does **not** increment the attempt count.
- **Directional hints:** Valid wrong guesses return `"Too low"` / `"Too high"` guidance.
- **Win & replay reset:** Guessing the secret number prints `"Correct!"`, and replying `yes` (or `y`) starts a fresh round with attempts reset.
- **Clean exit:** Replying `no` exits cleanly with the goodbye message and no traceback or encoding error.

---

## 5. Test Pyramid Guardrail

Track the test pyramid by **execution layer and speed**, not by directory name. `tests/acceptance/` holds fast in-process ATDD contracts required by [`acceptance-check.yml`](../.github/workflows/acceptance-check.yml), not solely slow E2E tests.

### R3 Baseline Snapshot (`46` tests, `~2.6s`)

| Layer | Count | Share |
| :--- | ---: | ---: |
| **Unit / static checks** | `22` | `48%` |
| **Integration / tooling** | `18` | `39%` |
| **True game E2E (subprocess)** | `6` | `13%` |

### Forward-Looking Sizing Rule (`DEV-03` Web UI & `DEV-10` Backend)

- Keep `tests/acceptance/` to **1–5 lean black-box contract/journey tests per feature** to avoid [`CODEOWNERS`](../.github/CODEOWNERS) friction and brittle coupling.
- Put **exhaustive edge-case matrices and internal helper unit tests** in root `test_*.py`.
- Reserve slow browser/API E2E tests for a thin set of critical user journeys.
- Do **not** mass-move existing locked acceptance tests (preserves [`acceptance-check.yml`](../.github/workflows/acceptance-check.yml) history).
