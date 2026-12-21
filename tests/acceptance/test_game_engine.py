"""Acceptance tests for MNT-13: Pure game-engine API contract (ADR-001).

Stdlib-only, zero-network acceptance tests run under:
    python -m unittest discover -v -s tests/acceptance -p "test_*.py"
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

import guess  # noqa: E402

EXPECTED_SYMBOLS = (
    "GameConfig",
    "RoundState",
    "GuessResult",
    "parse_guess",
    "new_round",
    "submit_guess",
)


class TestGameEngineContract(unittest.TestCase):
    """MNT-13: Pure game-engine contract defined in docs/adr/001-game-engine-contract.md."""

    def _require_symbol(self, name: str):
        self.assertTrue(
            hasattr(guess, name),
            f"Missing ADR-001 symbol guess.{name}",
        )
        return getattr(guess, name)

    def test_contract_symbols_exist(self) -> None:
        missing = [name for name in EXPECTED_SYMBOLS if not hasattr(guess, name)]
        self.assertEqual(
            missing,
            [],
            f"Missing ADR-001 game-engine symbols on guess: {missing}",
        )

    def test_parse_guess_valid_and_whitespace(self) -> None:
        parse_guess = self._require_symbol("parse_guess")

        self.assertEqual(parse_guess("50"), (50, "ok"))
        self.assertEqual(parse_guess("  50  "), (50, "ok"))
        self.assertEqual(parse_guess("1"), (1, "ok"))
        self.assertEqual(parse_guess("100"), (100, "ok"))
        self.assertEqual(parse_guess(" 15 ", 10, 20), (15, "ok"))

    def test_parse_guess_rejects_invalid_inputs(self) -> None:
        parse_guess = self._require_symbol("parse_guess")

        for raw in ("²", "١", "abc", "", "   ", "3.14", "-5"):
            with self.subTest(raw=raw):
                self.assertEqual(parse_guess(raw), (None, "invalid"))

    def test_parse_guess_rejects_out_of_range_inputs(self) -> None:
        parse_guess = self._require_symbol("parse_guess")

        for raw in ("0", "101", "999"):
            with self.subTest(raw=raw):
                self.assertEqual(parse_guess(raw), (None, "out_of_range"))

        self.assertEqual(parse_guess("9", 10, 20), (None, "out_of_range"))
        self.assertEqual(parse_guess("21", 10, 20), (None, "out_of_range"))

    def test_new_round_uses_injected_rng_and_initializes_state(self) -> None:
        GameConfig = self._require_symbol("GameConfig")
        RoundState = self._require_symbol("RoundState")
        new_round = self._require_symbol("new_round")

        calls: list[tuple[int, int]] = []

        def fake_rng(low: int, high: int) -> int:
            calls.append((low, high))
            return 42

        config = GameConfig(min_val=10, max_val=90)
        state = new_round(config, rng=fake_rng)

        self.assertIsInstance(state, RoundState)
        self.assertEqual(calls, [(10, 90)])
        self.assertEqual(state.secret_number, 42)
        self.assertEqual(state.config, config)
        self.assertEqual(state.attempts, 0)
        self.assertFalse(state.finished)
        self.assertFalse(state.won)

        with self.assertRaises(ValueError):
            new_round(GameConfig(min_val=50, max_val=10), rng=fake_rng)
        with self.assertRaises(ValueError):
            new_round(GameConfig(min_val=1, max_val=10, max_attempts=0), rng=fake_rng)

    def test_submit_guess_pure_flow_and_attempt_accounting(self) -> None:
        GameConfig = self._require_symbol("GameConfig")
        GuessResult = self._require_symbol("GuessResult")
        new_round = self._require_symbol("new_round")
        submit_guess = self._require_symbol("submit_guess")

        state = new_round(GameConfig(), rng=lambda _lo, _hi: 50)

        for bad_raw in ("abc", "²"):
            res = submit_guess(state, bad_raw)
            self.assertIsInstance(res, GuessResult)
            self.assertEqual(res.status, "invalid")
            self.assertIsNone(res.guess)
            self.assertEqual(res.attempts, 0)
            self.assertFalse(res.round_over)
            self.assertFalse(res.won)
            self.assertEqual(state.attempts, 0)

        for oor_raw in ("0", "101"):
            res = submit_guess(state, oor_raw)
            self.assertIsInstance(res, GuessResult)
            self.assertEqual(res.status, "out_of_range")
            self.assertIsNone(res.guess)
            self.assertEqual(res.attempts, 0)
            self.assertFalse(res.round_over)
            self.assertFalse(res.won)
            self.assertEqual(state.attempts, 0)

        low_res = submit_guess(state, "25")
        self.assertEqual(low_res.status, "too_low")
        self.assertEqual(low_res.message, "🔻 Too low!")
        self.assertEqual(low_res.guess, 25)
        self.assertEqual(low_res.attempts, 1)
        self.assertFalse(low_res.round_over)
        self.assertFalse(low_res.won)

        high_res = submit_guess(state, "75")
        self.assertEqual(high_res.status, "too_high")
        self.assertEqual(high_res.message, "🔺 Too high!")
        self.assertEqual(high_res.guess, 75)
        self.assertEqual(high_res.attempts, 2)
        self.assertFalse(high_res.round_over)
        self.assertFalse(high_res.won)

        win_res = submit_guess(state, "50")
        self.assertEqual(win_res.status, "correct")
        self.assertEqual(win_res.message, "Correct!")
        self.assertEqual(win_res.guess, 50)
        self.assertEqual(win_res.attempts, 3)
        self.assertTrue(win_res.round_over)
        self.assertTrue(win_res.won)
        self.assertTrue(state.finished)
        self.assertTrue(state.won)

        after_res = submit_guess(state, "50")
        self.assertEqual(after_res.attempts, 3)
        self.assertEqual(state.attempts, 3)
        self.assertTrue(after_res.round_over)

    def test_submit_guess_respects_max_attempts(self) -> None:
        GameConfig = self._require_symbol("GameConfig")
        new_round = self._require_symbol("new_round")
        submit_guess = self._require_symbol("submit_guess")

        state = new_round(
            GameConfig(min_val=1, max_val=100, max_attempts=2),
            rng=lambda _lo, _hi: 50,
        )

        first = submit_guess(state, "10")
        self.assertEqual(first.attempts, 1)
        self.assertFalse(first.round_over)
        self.assertFalse(first.won)

        second = submit_guess(state, "90")
        self.assertEqual(second.attempts, 2)
        self.assertTrue(second.round_over)
        self.assertFalse(second.won)
        self.assertTrue(state.finished)
        self.assertFalse(state.won)

    def test_backward_compatibility_check_guess_and_play_game(self) -> None:
        self.assertEqual(guess.check_guess(50, 49), "🔻 Too low!")
        self.assertEqual(guess.check_guess(50, 51), "🔺 Too high!")
        self.assertEqual(guess.check_guess(50, 50), "Correct!")
        self.assertTrue(callable(guess.play_game))


if __name__ == "__main__":
    unittest.main()
