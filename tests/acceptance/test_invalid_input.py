"""Acceptance tests for MNT-04: ASCII-digit-only guess validation.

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

INVALID_MESSAGE = "❌ Please enter a valid number."
INVALID_INPUTS = (
    "",
    "   ",
    "abc",
    "-5",
    "3.14",
    "²",  # Unicode superscript digit (U+00B2)
    "١",  # Arabic-Indic digit one (U+0661)
    "₂",  # Unicode subscript digit two (U+2082)
    "５",  # Fullwidth digit five (U+FF15)
    "५",  # Devanagari digit five (U+096B)
    "5²",  # Mixed ASCII + superscript
    "١2",  # Mixed Arabic-Indic + ASCII
    "+50",  # Leading plus sign (accepted by int())
    "1_000",  # Numeric underscore separator (accepted by int())
)


class TestInvalidInputValidation(unittest.TestCase):
    """MNT-04: Reject non-ASCII-digit guesses without incrementing attempts."""

    def test_invalid_inputs_rejected_without_incrementing_attempts(self) -> None:
        for bad_input in INVALID_INPUTS:
            with self.subTest(guess_input=bad_input):
                with patch("random.randint", return_value=50), \
                     patch("builtins.input", side_effect=[bad_input, "50", "no"]), \
                     patch("builtins.print") as mock_print:
                    guess.play_game()

                printed_texts = [args[0] if args else "" for args, _ in mock_print.call_args_list]
                self.assertEqual(
                    printed_texts.count(INVALID_MESSAGE),
                    1,
                    f"Expected {bad_input!r} to print {INVALID_MESSAGE!r} once; got: {printed_texts}",
                )
                self.assertIn(
                    "✅ Correct! You guessed it in 1 attempts. Well done!",
                    printed_texts,
                )
                self.assertEqual(printed_texts.count("👋 Thanks for playing!"), 1)

    def test_multiple_consecutive_invalid_inputs_do_not_increment_attempts(self) -> None:
        inputs = [*INVALID_INPUTS, "50", "no"]
        with patch("random.randint", return_value=50), \
             patch("builtins.input", side_effect=inputs), \
             patch("builtins.print") as mock_print:
            guess.play_game()

        printed_texts = [args[0] if args else "" for args, _ in mock_print.call_args_list]
        self.assertEqual(
            printed_texts.count(INVALID_MESSAGE),
            len(INVALID_INPUTS),
            f"Expected {len(INVALID_INPUTS)} invalid-input messages; got: {printed_texts}",
        )
        self.assertIn(
            "✅ Correct! You guessed it in 1 attempts. Well done!",
            printed_texts,
        )
        self.assertEqual(printed_texts.count("👋 Thanks for playing!"), 1)


if __name__ == "__main__":
    unittest.main()
