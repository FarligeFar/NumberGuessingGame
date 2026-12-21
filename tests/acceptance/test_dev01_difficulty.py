"""Acceptance tests for DEV-01: Difficulty presets, custom CLI range/attempts,
GameConfig validation fixes, and play_game() loss reveal.

Stdlib-only, zero-network acceptance tests run under:
    python -m unittest discover -s tests/acceptance -p "test_dev01_*.py" -v
"""

from __future__ import annotations

import os
import subprocess
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

import guess  # noqa: E402


class TestGameConfigValidation(unittest.TestCase):
    """R3 bug #1: GameConfig rejects negative min_val and bool values."""

    def test_rejects_negative_min_val(self) -> None:
        with self.assertRaises(ValueError):
            guess.GameConfig(min_val=-1, max_val=10)

    def test_rejects_bool_values(self) -> None:
        cases = [
            ("min_val=True", dict(min_val=True, max_val=10)),
            ("min_val=False", dict(min_val=False, max_val=10)),
            ("max_val=True", dict(min_val=0, max_val=True)),
            ("max_val=False", dict(min_val=0, max_val=False)),
            ("max_attempts=True", dict(min_val=1, max_val=10, max_attempts=True)),
            ("max_attempts=False", dict(min_val=1, max_val=10, max_attempts=False)),
        ]
        for label, kwargs in cases:
            with self.subTest(case=label):
                with self.assertRaises(ValueError):
                    guess.GameConfig(**kwargs)

    def test_rejects_non_int_values(self) -> None:
        cases = [
            ("min_val=1.5", dict(min_val=1.5, max_val=10)),
            ("max_val='10'", dict(min_val=1, max_val="10")),
            ("max_attempts=2.5", dict(min_val=1, max_val=10, max_attempts=2.5)),
        ]
        for label, kwargs in cases:
            with self.subTest(case=label):
                with self.assertRaises(ValueError):
                    guess.GameConfig(**kwargs)


class TestPlayGameDifficultyAndLossFlow(unittest.TestCase):
    """R3 bug #2 & DEV-01: play_game(config=...) loss reveal and attempt rules."""

    def test_loss_reveals_secret_before_replay_prompt(self) -> None:
        config = guess.GameConfig(min_val=1, max_val=10, max_attempts=2)
        events: list[tuple[str, str]] = []

        def fake_input(prompt: str = "") -> str:
            events.append(("input", prompt))
            return inputs.pop(0)

        def fake_print(*args: object, **_kwargs: object) -> None:
            events.append(("print", " ".join(str(a) for a in args)))

        inputs = ["2", "9", "no"]
        with patch("random.randint", return_value=7), \
             patch("builtins.input", side_effect=fake_input), \
             patch("builtins.print", side_effect=fake_print):
            guess.play_game(config=config)

        replay_idx = next(
            (i for i, (kind, text) in enumerate(events) if kind == "input" and "play again" in text.lower()),
            None,
        )
        self.assertIsNotNone(replay_idx, "Expected replay prompt after losing round")

        printed_before_replay = [
            text for kind, text in events[:replay_idx] if kind == "print"
        ]
        loss_lines = [
            line for line in printed_before_replay
            if "Out of attempts" in line and "7" in line
        ]
        self.assertTrue(
            loss_lines,
            f"Expected loss message with 'Out of attempts' and secret '7' before replay prompt; got: {printed_before_replay}",
        )
        self.assertTrue(
            any("Too low!" in line for line in printed_before_replay),
            f"Expected feedback message for first guess; got: {printed_before_replay}",
        )
        self.assertTrue(
            any("Too high!" in line for line in printed_before_replay),
            f"Expected result.message for final losing guess; got: {printed_before_replay}",
        )

    def test_invalid_and_out_of_range_guesses_do_not_burn_attempts(self) -> None:
        config = guess.GameConfig(min_val=1, max_val=10, max_attempts=2)
        inputs = ["abc", "99", "2", "xyz", "0", "7", "no"]

        with patch("random.randint", return_value=7), \
             patch("builtins.input", side_effect=inputs), \
             patch("builtins.print") as mock_print:
            guess.play_game(config=config)

        printed = [" ".join(str(a) for a in args) for args, _ in mock_print.call_args_list]
        self.assertTrue(
            any("Correct!" in line and "2 attempts" in line for line in printed),
            f"Expected win on 2 valid attempts after invalid/out-of-range guesses; got: {printed}",
        )
        self.assertFalse(
            any("Out of attempts" in line for line in printed),
            f"Did not expect loss message when winning; got: {printed}",
        )

    def test_win_on_exact_last_attempt_counts_as_win(self) -> None:
        config = guess.GameConfig(min_val=1, max_val=10, max_attempts=2)
        inputs = ["3", "7", "no"]

        with patch("random.randint", return_value=7), \
             patch("builtins.input", side_effect=inputs), \
             patch("builtins.print") as mock_print:
            guess.play_game(config=config)

        printed = [" ".join(str(a) for a in args) for args, _ in mock_print.call_args_list]
        self.assertTrue(
            any("Correct!" in line and "2 attempts" in line for line in printed),
            f"Expected win message on exact last attempt; got: {printed}",
        )
        self.assertFalse(
            any("Out of attempts" in line for line in printed),
            f"Did not expect loss message on exact last attempt win; got: {printed}",
        )

    def test_play_game_single_value_range(self) -> None:
        config = guess.GameConfig(min_val=5, max_val=5, max_attempts=1)
        inputs = ["5", "no"]

        with patch("builtins.input", side_effect=inputs), \
             patch("builtins.print") as mock_print:
            guess.play_game(config=config)

        printed = [" ".join(str(a) for a in args) for args, _ in mock_print.call_args_list]
        self.assertTrue(
            any("between 5 and 5" in line for line in printed),
            f"Expected range prompt 'between 5 and 5'; got: {printed}",
        )
        self.assertTrue(
            any("Correct!" in line and "1 attempts" in line for line in printed),
            f"Expected win in 1 attempt; got: {printed}",
        )


class TestCliFlags(unittest.TestCase):
    """DEV-01: CLI subprocess smoke tests for argparse flags."""

    def _run_cli(self, args: list[str], stdin_data: str) -> subprocess.CompletedProcess[str]:
        env = os.environ.copy()
        env["PYTHONIOENCODING"] = "utf-8"
        return subprocess.run(
            [sys.executable, str(REPO_ROOT / "guess.py"), *args],
            input=stdin_data,
            text=True,
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            timeout=10,
            env=env,
        )

    def _run_cli_deterministic(
        self, args: list[str], stdin_data: str
    ) -> subprocess.CompletedProcess[str]:
        env = os.environ.copy()
        env["PYTHONIOENCODING"] = "utf-8"
        script_path = str(REPO_ROOT / "guess.py")
        driver = (
            "import random, runpy, sys; "
            "random.randint = lambda a, b: a; "
            f"sys.argv = [{script_path!r}, *{args!r}]; "
            f"runpy.run_path({script_path!r}, run_name='__main__')"
        )
        return subprocess.run(
            [sys.executable, "-c", driver],
            input=stdin_data,
            text=True,
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            timeout=10,
            env=env,
        )

    def test_cli_single_value_range_wins_on_first_guess(self) -> None:
        proc = self._run_cli(["--min", "5", "--max", "5", "--max-attempts", "1"], "5\nno\n")
        self.assertEqual(proc.returncode, 0, f"stderr: {proc.stderr}\nstdout: {proc.stdout}")
        self.assertIn("between 5 and 5", proc.stdout)
        self.assertIn("Correct!", proc.stdout)
        self.assertIn("1 attempts", proc.stdout)
        self.assertNotIn("Out of attempts", proc.stdout)

    def test_cli_difficulty_presets_range_and_attempt_cap(self) -> None:
        presets = [
            ("easy", 1, 50, 10),
            ("medium", 1, 100, 7),
            ("hard", 1, 500, 10),
        ]
        for name, min_val, max_val, max_attempts in presets:
            with self.subTest(difficulty=name):
                # Deterministic secret is min_val (1); feed max_attempts wrong guesses ("2") + "no".
                stdin_data = "2\n" * max_attempts + "no\n"
                proc = self._run_cli_deterministic(["--difficulty", name], stdin_data)
                self.assertEqual(
                    proc.returncode, 0, f"stderr: {proc.stderr}\nstdout: {proc.stdout}"
                )
                self.assertIn(f"between {min_val} and {max_val}", proc.stdout)
                self.assertIn("Out of attempts", proc.stdout)
                self.assertEqual(
                    proc.stdout.count("Take a guess:"),
                    max_attempts,
                    f"Expected exactly {max_attempts} guess prompts for {name}; stdout:\n{proc.stdout}",
                )
                loss_lines = [
                    line for line in proc.stdout.splitlines() if "Out of attempts" in line
                ]
                self.assertTrue(
                    any(str(min_val) in line for line in loss_lines),
                    f"Expected secret '{min_val}' revealed in loss line; got: {loss_lines}",
                )

    def test_cli_rejects_invalid_flags(self) -> None:
        cases = [
            ("bogus_difficulty", ["--difficulty", "bogus"]),
            ("min_greater_than_max", ["--min", "20", "--max", "10"]),
        ]
        for label, args in cases:
            with self.subTest(case=label):
                proc = self._run_cli(args, "")
                self.assertNotEqual(
                    proc.returncode, 0, f"Expected non-zero exit for {args}; stdout:\n{proc.stdout}"
                )
                self.assertNotIn(
                    "EOFError", proc.stderr, f"CLI ignored flags and hit EOFError: {proc.stderr}"
                )
                self.assertNotIn(
                    "Traceback", proc.stderr, f"Expected clean CLI error, not traceback: {proc.stderr}"
                )


if __name__ == "__main__":
    unittest.main()
