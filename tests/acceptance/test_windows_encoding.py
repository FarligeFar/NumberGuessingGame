"""Acceptance tests for MNT-08: Windows non-UTF-8 (cp1252) emoji safety.

Stdlib-only, zero-network acceptance tests run under:
    python -m unittest discover -v -s tests/acceptance -p "test_*.py"
"""

from __future__ import annotations

import os
import subprocess
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

import guess  # noqa: E402


class TestWindowsCp1252EncodingSafety(unittest.TestCase):
    """MNT-08: CLI runs cleanly under cp1252 while keeping check_guess() emojis."""

    def test_subprocess_cp1252_exits_cleanly_with_readable_output(self) -> None:
        env = os.environ.copy()
        env["PYTHONIOENCODING"] = "cp1252"
        env["PYTHONUTF8"] = "0"

        # Invalid input + full 1..100 sweep + "no" guarantees termination in one round
        # regardless of the randomly chosen secret_number (1..100).
        stdin_payload = "abc\n" + "\n".join(str(n) for n in range(1, 101)) + "\nno\n"

        result = subprocess.run(
            [sys.executable, str(REPO_ROOT / "guess.py")],
            input=stdin_payload,
            capture_output=True,
            text=True,
            encoding="cp1252",
            errors="replace",
            env=env,
            cwd=str(REPO_ROOT),
            timeout=5,
            check=False,
        )

        self.assertEqual(
            result.returncode,
            0,
            f"Expected returncode 0 under cp1252, got {result.returncode}.\n"
            f"stderr:\n{result.stderr}\nstdout:\n{result.stdout}",
        )
        self.assertNotIn(
            "UnicodeEncodeError",
            result.stderr,
            f"Unexpected UnicodeEncodeError in stderr:\n{result.stderr}",
        )
        self.assertIn("Welcome to the Number Guessing Game!", result.stdout)
        self.assertIn("Please enter a valid number.", result.stdout)
        self.assertIn("Correct!", result.stdout)
        self.assertIn("Thanks for playing!", result.stdout)

    def test_subprocess_cp1252_all_emoji_lines_deterministic(self) -> None:
        env = os.environ.copy()
        env["PYTHONIOENCODING"] = "cp1252"
        env["PYTHONUTF8"] = "0"

        script = (
            "from unittest.mock import patch; "
            "import guess; "
            "patch('random.randint', side_effect=[50, 20]).start(); "
            "guess.play_game()"
        )
        stdin_payload = "abc\n25\n75\n50\nyes\n20\nno\n"

        result = subprocess.run(
            [sys.executable, "-c", script],
            input=stdin_payload,
            capture_output=True,
            text=True,
            encoding="cp1252",
            errors="replace",
            env=env,
            cwd=str(REPO_ROOT),
            timeout=5,
            check=False,
        )

        self.assertEqual(
            result.returncode,
            0,
            f"Expected returncode 0 under cp1252, got {result.returncode}.\n"
            f"stderr:\n{result.stderr}\nstdout:\n{result.stdout}",
        )
        self.assertNotIn(
            "UnicodeEncodeError",
            result.stderr,
            f"Unexpected UnicodeEncodeError in stderr:\n{result.stderr}",
        )
        expected_lines = (
            "Welcome to the Number Guessing Game!",
            "Please enter a valid number.",
            "Too low!",
            "Too high!",
            "Correct!",
            "Starting a new game...",
            "Thanks for playing!",
        )
        for text in expected_lines:
            self.assertIn(text, result.stdout)

    def test_check_guess_preserves_exact_emoji_strings(self) -> None:
        # Locked by MNT-03 / ADR-001: encoding safety must stay at the CLI stdout boundary.
        self.assertEqual(guess.check_guess(50, 49), "🔻 Too low!")
        self.assertEqual(guess.check_guess(50, 51), "🔺 Too high!")
        self.assertEqual(guess.check_guess(50, 50), "Correct!")


if __name__ == "__main__":
    unittest.main()
