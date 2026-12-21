"""Acceptance tests for MNT-34: Post-finish submit_guess() status contract.

Stdlib-only, zero-network acceptance tests run under:
    python -m unittest discover -s tests/acceptance -p "test_mnt34_*.py" -v
"""

from __future__ import annotations

import sys
import typing
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

import guess  # noqa: E402


class TestPostFinishSubmitGuess(unittest.TestCase):
    """MNT-34: submit_guess() returns status='round_over' when state.finished is True."""

    def test_guess_status_includes_round_over(self) -> None:
        self.assertIn("round_over", typing.get_args(guess.GuessStatus))

    def test_submit_guess_after_win_returns_round_over_without_mutating_state(self) -> None:
        state = guess.new_round(
            config=guess.GameConfig(min_val=1, max_val=100),
            rng=lambda _lo, _hi: 42,
        )
        win_result = guess.submit_guess(state, "42")
        self.assertEqual(win_result.status, "correct")
        self.assertTrue(state.finished)
        self.assertTrue(state.won)
        attempts_before = state.attempts

        for raw in ("50", "abc"):
            with self.subTest(raw=raw):
                result = guess.submit_guess(state, raw)
                self.assertEqual(result.status, "round_over")
                self.assertNotEqual(result.status, "invalid")
                self.assertNotEqual(result.status, "correct")
                self.assertEqual(result.message, "Round is already over.")
                self.assertIsNone(result.guess)
                self.assertEqual(result.attempts, attempts_before)
                self.assertTrue(result.round_over)
                self.assertTrue(result.won)
                self.assertEqual(state.attempts, attempts_before)
                self.assertTrue(state.finished)
                self.assertTrue(state.won)

    def test_submit_guess_after_loss_returns_round_over_without_mutating_state(self) -> None:
        state = guess.new_round(
            config=guess.GameConfig(min_val=1, max_val=100, max_attempts=1),
            rng=lambda _lo, _hi: 42,
        )
        loss_result = guess.submit_guess(state, "10")
        self.assertEqual(loss_result.status, "too_low")
        self.assertTrue(loss_result.round_over)
        self.assertFalse(loss_result.won)
        self.assertTrue(state.finished)
        self.assertFalse(state.won)
        attempts_before = state.attempts

        for raw in ("50", "42"):
            with self.subTest(raw=raw):
                result = guess.submit_guess(state, raw)
                self.assertEqual(result.status, "round_over")
                self.assertNotEqual(result.status, "invalid")
                self.assertNotEqual(result.status, "correct")
                self.assertEqual(result.message, "Round is already over.")
                self.assertIsNone(result.guess)
                self.assertEqual(result.attempts, attempts_before)
                self.assertTrue(result.round_over)
                self.assertFalse(result.won)
                self.assertEqual(state.attempts, attempts_before)
                self.assertTrue(state.finished)
                self.assertFalse(state.won)


if __name__ == "__main__":
    unittest.main()
