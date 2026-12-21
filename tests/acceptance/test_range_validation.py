"""Acceptance tests for MNT-11: Range validation for guesses (1..100).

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

OUT_OF_RANGE_INPUTS = ("0", "101", "999")
WELCOME_RANGE_LINE = "I'm thinking of a number between 1 and 100."
GOODBYE_MESSAGE = "👋 Thanks for playing!"


def _printed_lines(mock_print) -> list[str]:
    return [str(args[0]) if args else "" for args, _ in mock_print.call_args_list]


def _range_rejection_lines(printed_texts: list[str]) -> list[str]:
    return [
        line
        for line in printed_texts
        if line != WELCOME_RANGE_LINE and "1" in line and "100" in line
    ]


class TestRangeValidation(unittest.TestCase):
    """MNT-11: Reject out-of-range integer guesses without incrementing attempts."""

    def test_out_of_range_inputs_rejected_without_incrementing_attempts(self) -> None:
        for bad_input in OUT_OF_RANGE_INPUTS:
            with self.subTest(guess_input=bad_input):
                with patch("random.randint", return_value=50), \
                     patch("builtins.input", side_effect=[bad_input, "50", "no"]), \
                     patch("builtins.print") as mock_print:
                    guess.play_game()

                printed_texts = _printed_lines(mock_print)
                self.assertEqual(
                    len(_range_rejection_lines(printed_texts)),
                    1,
                    f"Expected {bad_input!r} to print a range rejection message referencing "
                    f"both '1' and '100'; got: {printed_texts}",
                )
                self.assertFalse(
                    any("Too low!" in line or "Too high!" in line for line in printed_texts),
                    f"Expected {bad_input!r} not to print 'Too low!' or 'Too high!'; "
                    f"got: {printed_texts}",
                )
                self.assertIn(
                    "✅ Correct! You guessed it in 1 attempts. Well done!",
                    printed_texts,
                )
                self.assertEqual(printed_texts.count(GOODBYE_MESSAGE), 1)

    def test_boundary_values_accepted_and_increment_attempts(self) -> None:
        cases = (
            ("1", 50, "Too low!", 2),
            ("100", 50, "Too high!", 2),
            ("1", 1, "Correct!", 1),
            ("100", 100, "Correct!", 1),
        )
        for boundary_guess, secret, expected_hint, expected_attempts in cases:
            with self.subTest(boundary_guess=boundary_guess, secret=secret):
                inputs = [boundary_guess, "no"] if secret == int(boundary_guess) else [
                    boundary_guess,
                    str(secret),
                    "no",
                ]
                with patch("random.randint", return_value=secret), \
                     patch("builtins.input", side_effect=inputs), \
                     patch("builtins.print") as mock_print:
                    guess.play_game()

                printed_texts = _printed_lines(mock_print)
                self.assertTrue(
                    any(expected_hint in line for line in printed_texts),
                    f"Expected {expected_hint!r} for boundary guess {boundary_guess!r} "
                    f"(secret={secret}); got: {printed_texts}",
                )
                self.assertIn(
                    f"✅ Correct! You guessed it in {expected_attempts} attempts. Well done!",
                    printed_texts,
                )
                self.assertEqual(printed_texts.count(GOODBYE_MESSAGE), 1)

    def test_multiple_consecutive_out_of_range_inputs_do_not_increment_attempts(self) -> None:
        inputs = ["0", "101", "999", "50", "no"]
        with patch("random.randint", return_value=50), \
             patch("builtins.input", side_effect=inputs), \
             patch("builtins.print") as mock_print:
            guess.play_game()

        printed_texts = _printed_lines(mock_print)
        self.assertEqual(
            len(_range_rejection_lines(printed_texts)),
            len(OUT_OF_RANGE_INPUTS),
            f"Expected {len(OUT_OF_RANGE_INPUTS)} range rejection messages referencing "
            f"both '1' and '100'; got: {printed_texts}",
        )
        self.assertFalse(
            any("Too low!" in line or "Too high!" in line for line in printed_texts),
            f"Expected no 'Too low!' or 'Too high!' messages; got: {printed_texts}",
        )
        self.assertIn(
            "✅ Correct! You guessed it in 1 attempts. Well done!",
            printed_texts,
        )
        self.assertEqual(printed_texts.count(GOODBYE_MESSAGE), 1)


if __name__ == "__main__":
    unittest.main()
