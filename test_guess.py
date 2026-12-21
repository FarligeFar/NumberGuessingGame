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

# Kør kun testene, hvis denne fil køres direkte (ikke ved import)
if __name__ == '__main__':
    unittest.main()
