import unittest
from unittest.mock import patch
import guess  # your game code file name (guess.py)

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

# Kør kun testene, hvis denne fil køres direkte (ikke ved import)
if __name__ == '__main__':
    unittest.main()
