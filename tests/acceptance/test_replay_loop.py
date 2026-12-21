"""Acceptance tests for MNT-10: Iterative replay loop (no recursion depth limit).

Stdlib-only, zero-network acceptance tests run under:
    python -m unittest discover -v -s tests/acceptance -p "test_*.py"
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path
from unittest.mock import patch

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

import guess  # noqa: E402

ROUNDS = 1100
WELCOME_MESSAGE = "🎯 Welcome to the Number Guessing Game!"
NEW_GAME_MESSAGE = "\n🔁 Starting a new game...\n"
WIN_MESSAGE = "✅ Correct! You guessed it in 1 attempts. Well done!"
GOODBYE_MESSAGE = "👋 Thanks for playing!"


class TestReplayLoop(unittest.TestCase):
    """MNT-10: Consecutive replays must iterate without raising RecursionError."""

    def test_consecutive_replays_do_not_hit_recursion_limit(self) -> None:
        inputs = ["50", "yes"] * (ROUNDS - 1) + ["50", "no"]

        with patch("random.randint", return_value=50) as mock_randint, \
             patch("builtins.input", side_effect=inputs), \
             patch("builtins.print") as mock_print:
            try:
                guess.play_game()
            except RecursionError as exc:
                self.fail(
                    f"play_game() raised RecursionError during {ROUNDS} consecutive rounds: {exc}"
                )

        self.assertEqual(mock_randint.call_count, ROUNDS)
        self.assertTrue(
            all(call.args == (1, 100) and not call.kwargs for call in mock_randint.call_args_list),
            "Expected every random.randint call to be random.randint(1, 100)",
        )

        printed_texts = [args[0] if args else "" for args, _ in mock_print.call_args_list]
        self.assertEqual(printed_texts.count(WELCOME_MESSAGE), ROUNDS)
        self.assertEqual(printed_texts.count(NEW_GAME_MESSAGE), ROUNDS - 1)
        self.assertEqual(printed_texts.count(WIN_MESSAGE), ROUNDS)
        self.assertEqual(printed_texts.count(GOODBYE_MESSAGE), 1)


if __name__ == "__main__":
    unittest.main()
