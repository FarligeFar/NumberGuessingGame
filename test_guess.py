import contextlib
import io
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import call, patch
import guess  # your game code file name (guess.py)


class TestCheckGuess(unittest.TestCase):

    def test_check_guess_exact_boundaries(self):
        cases = [
            (50, 49, "🔻 Too low!"),
            (50, 50, "Correct!"),
            (50, 51, "🔺 Too high!"),
            (2, 1, "🔻 Too low!"),
            (1, 1, "Correct!"),
            (99, 100, "🔺 Too high!"),
            (100, 100, "Correct!"),
        ]
        for secret, guessed, expected in cases:
            with self.subTest(secret=secret, guessed=guessed):
                self.assertEqual(guess.check_guess(secret, guessed), expected)


class TestGamePlay(unittest.TestCase):

    @patch('random.randint', return_value=50)  # fix secret number
    @patch('builtins.input', side_effect=['25', '75', '50', 'no'])  # inputs: too low, too high, correct, then no replay
    @patch('builtins.print')  # capture prints
    def test_play_game_all_outcomes(self, mock_print, mock_input, mock_randint):
        guess.play_game()

        printed_texts = [args[0] for args, _ in mock_print.call_args_list]

        # Check the messages are somewhere in the output (ignoring emojis)
        self.assertTrue(any("Too low!" in text for text in printed_texts))
        self.assertTrue(any("Too high!" in text for text in printed_texts))
        self.assertTrue(any("Correct!" in text for text in printed_texts))

    @patch('random.randint', side_effect=[50, 20])
    @patch('builtins.input', side_effect=["25", "50", "  YES  ", "20", "no"])
    @patch('builtins.print')
    def test_replay_yes_with_whitespace_and_case_resets_state(self, mock_print, mock_input, mock_randint):
        guess.play_game()

        printed_texts = [args[0] for args, _ in mock_print.call_args_list]

        self.assertIn("✅ Correct! You guessed it in 2 attempts. Well done!", printed_texts)
        self.assertEqual(printed_texts.count("\n🔁 Starting a new game...\n"), 1)
        self.assertIn("✅ Correct! You guessed it in 1 attempts. Well done!", printed_texts)
        self.assertEqual(printed_texts.count("🎯 Welcome to the Number Guessing Game!"), 2)
        self.assertEqual(printed_texts.count("👋 Thanks for playing!"), 1)
        self.assertEqual(mock_randint.call_count, 2)
        self.assertEqual(mock_randint.call_args_list, [call(1, 100), call(1, 100)])

    @patch('random.randint', side_effect=[40, 10])
    @patch('builtins.input', side_effect=["40", "y", "10", "no"])
    @patch('builtins.print')
    def test_replay_short_y_starts_new_round(self, mock_print, mock_input, mock_randint):
        guess.play_game()

        printed_texts = [args[0] for args, _ in mock_print.call_args_list]

        self.assertEqual(printed_texts.count("\n🔁 Starting a new game...\n"), 1)
        self.assertEqual(mock_randint.call_count, 2)
        self.assertIn("✅ Correct! You guessed it in 1 attempts. Well done!", printed_texts)
        self.assertEqual(printed_texts.count("👋 Thanks for playing!"), 1)

    def test_replay_non_yes_exits_cleanly(self):
        for replay_input in ["no", "n", "maybe", ""]:
            with self.subTest(replay_input=replay_input):
                with patch('random.randint', return_value=50) as mock_randint, \
                     patch('builtins.input', side_effect=["50", replay_input]), \
                     patch('builtins.print') as mock_print:
                    guess.play_game()

                printed_texts = [args[0] for args, _ in mock_print.call_args_list]

                self.assertNotIn("\n🔁 Starting a new game...\n", printed_texts)
                self.assertEqual(printed_texts.count("👋 Thanks for playing!"), 1)
                self.assertEqual(mock_randint.call_count, 1)

    def test_cli_entrypoint_smoke(self):
        script_path = Path(__file__).resolve().parent / "guess.py"
        # Feeding 1..100 guarantees hitting any secret number in 1..100; the next
        # token (k+1 for k<100, or "no" for k==100) is not yes/y so replay exits.
        cli_input = "\n".join(str(n) for n in range(1, 101)) + "\nno\n"

        proc = subprocess.run(
            [sys.executable, "-X", "utf8", str(script_path)],
            input=cli_input,
            text=True,
            encoding="utf-8",
            capture_output=True,
            check=False,
            timeout=5,
        )

        self.assertEqual(proc.returncode, 0, msg=f"stderr: {proc.stderr}")
        self.assertEqual(proc.stderr, "")
        self.assertIn("🎯 Welcome to the Number Guessing Game!", proc.stdout)
        self.assertIn("Correct!", proc.stdout)
        self.assertIn("👋 Thanks for playing!", proc.stdout)

    @patch('random.randint', return_value=42)
    @patch('builtins.input', side_effect=["10", "50", "no"])
    @patch('builtins.print')
    def test_play_game_loss_reveals_secret_number(self, mock_print, mock_input, mock_randint):
        cfg = guess.GameConfig(min_val=1, max_val=100, max_attempts=2)
        guess.play_game(config=cfg)

        printed_texts = [args[0] for args, _ in mock_print.call_args_list]

        self.assertTrue(any("Out of attempts" in text and "42" in text for text in printed_texts))
        self.assertEqual(printed_texts.count("👋 Thanks for playing!"), 1)
        self.assertEqual(mock_randint.call_count, 1)


class TestGameConfig(unittest.TestCase):

    def test_invalid_configs_raise_value_error(self):
        cases = [
            ("bool min_val", {"min_val": True}),
            ("non-int min_val", {"min_val": "1"}),
            ("bool max_val", {"max_val": False}),
            ("non-int max_val", {"max_val": 10.5}),
            ("bool max_attempts", {"max_attempts": True}),
            ("non-int max_attempts", {"max_attempts": "5"}),
            ("negative min_val", {"min_val": -1}),
            ("min_val greater than max_val", {"min_val": 50, "max_val": 10}),
            ("max_attempts zero", {"max_attempts": 0}),
            ("max_attempts negative", {"max_attempts": -2}),
        ]
        for label, kwargs in cases:
            with self.subTest(case=label):
                with self.assertRaises(ValueError):
                    guess.GameConfig(**kwargs)


class TestParseAndSubmitGuess(unittest.TestCase):

    def test_parse_guess_invalid_and_out_of_range(self):
        invalid_inputs = ["abc", "²", "", "-5"]
        for raw in invalid_inputs:
            with self.subTest(raw=raw):
                self.assertEqual(guess.parse_guess(raw), (None, "invalid"))

        out_of_range_inputs = ["0", "101"]
        for raw in out_of_range_inputs:
            with self.subTest(raw=raw):
                self.assertEqual(guess.parse_guess(raw), (None, "out_of_range"))

        self.assertEqual(guess.parse_guess(" 42 "), (42, "ok"))

    def test_submit_guess_invalid_and_out_of_range_do_not_consume_attempts(self):
        state = guess.new_round(guess.GameConfig(min_val=1, max_val=100, max_attempts=2), rng=lambda _a, _b: 50)

        for raw, expected_status in [("abc", "invalid"), ("²", "invalid"), ("0", "out_of_range"), ("101", "out_of_range")]:
            with self.subTest(raw=raw):
                result = guess.submit_guess(state, raw)
                self.assertEqual(result.status, expected_status)
                self.assertIsNone(result.guess)
                self.assertEqual(result.attempts, 0)
                self.assertFalse(result.round_over)
                self.assertFalse(result.won)

    def test_submit_guess_win_and_round_over(self):
        state = guess.new_round(guess.GameConfig(min_val=1, max_val=100, max_attempts=3), rng=lambda _a, _b: 50)

        win = guess.submit_guess(state, "50")
        self.assertEqual(win.status, "correct")
        self.assertEqual(win.guess, 50)
        self.assertEqual(win.attempts, 1)
        self.assertTrue(win.round_over)
        self.assertTrue(win.won)

        after = guess.submit_guess(state, "25")
        self.assertEqual(after.status, "round_over")
        self.assertIsNone(after.guess)
        self.assertEqual(after.attempts, 1)
        self.assertTrue(after.round_over)
        self.assertTrue(after.won)

    def test_submit_guess_loss_and_round_over(self):
        state = guess.new_round(guess.GameConfig(min_val=1, max_val=100, max_attempts=2), rng=lambda _a, _b: 50)

        first = guess.submit_guess(state, "25")
        self.assertEqual(first.status, "too_low")
        self.assertEqual(first.attempts, 1)
        self.assertFalse(first.round_over)
        self.assertFalse(first.won)

        second = guess.submit_guess(state, "75")
        self.assertEqual(second.status, "too_high")
        self.assertEqual(second.attempts, 2)
        self.assertTrue(second.round_over)
        self.assertFalse(second.won)

        after = guess.submit_guess(state, "50")
        self.assertEqual(after.status, "round_over")
        self.assertIsNone(after.guess)
        self.assertEqual(after.attempts, 2)
        self.assertTrue(after.round_over)
        self.assertFalse(after.won)


class TestParseCliArgs(unittest.TestCase):

    def test_default_args(self):
        self.assertEqual(guess._parse_cli_args([]), guess.GameConfig())

    def test_difficulty_presets(self):
        for name, expected in guess.DIFFICULTY_PRESETS.items():
            with self.subTest(difficulty=name):
                self.assertEqual(guess._parse_cli_args(["--difficulty", name]), expected)

    def test_custom_overrides(self):
        cfg = guess._parse_cli_args(["--min", "5", "--max", "20", "--max-attempts", "4"])
        self.assertEqual(cfg, guess.GameConfig(min_val=5, max_val=20, max_attempts=4))

        preset_override = guess._parse_cli_args(["--difficulty", "easy", "--max-attempts", "3"])
        self.assertEqual(preset_override, guess.GameConfig(min_val=1, max_val=50, max_attempts=3))

    def test_invalid_combination_exits(self):
        with contextlib.redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit) as ctx:
                guess._parse_cli_args(["--min", "10", "--max", "5"])
        self.assertEqual(ctx.exception.code, 2)

# Kør kun testene, hvis denne fil køres direkte (ikke ved import)
if __name__ == '__main__':
    unittest.main()
