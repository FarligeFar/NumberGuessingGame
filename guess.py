import argparse
from collections.abc import Callable
from dataclasses import dataclass, field
import random
import sys
from typing import Literal

GuessStatus = Literal["invalid", "out_of_range", "too_low", "too_high", "correct", "round_over"]


@dataclass(frozen=True)
class GameConfig:
    min_val: int = 1
    max_val: int = 100
    max_attempts: int | None = None

    def __post_init__(self) -> None:
        if isinstance(self.min_val, bool) or not isinstance(self.min_val, int):
            raise ValueError("min_val must be an integer")
        if isinstance(self.max_val, bool) or not isinstance(self.max_val, int):
            raise ValueError("max_val must be an integer")
        if self.max_attempts is not None and (
            isinstance(self.max_attempts, bool) or not isinstance(self.max_attempts, int)
        ):
            raise ValueError("max_attempts must be an integer when specified")
        if self.min_val < 0:
            raise ValueError("min_val must be non-negative")
        if self.min_val > self.max_val:
            raise ValueError("min_val must be less than or equal to max_val")
        if self.max_attempts is not None and self.max_attempts < 1:
            raise ValueError("max_attempts must be at least 1 when specified")


DIFFICULTY_PRESETS: dict[str, GameConfig] = {
    "easy": GameConfig(min_val=1, max_val=50, max_attempts=10),
    "medium": GameConfig(min_val=1, max_val=100, max_attempts=7),
    "hard": GameConfig(min_val=1, max_val=500, max_attempts=10),
}


@dataclass
class RoundState:
    secret_number: int
    config: GameConfig = field(default_factory=GameConfig)
    attempts: int = 0
    finished: bool = False
    won: bool = False


@dataclass(frozen=True)
class GuessResult:
    status: GuessStatus
    message: str
    guess: int | None
    attempts: int
    round_over: bool
    won: bool


def check_guess(secret_number, guess):
    if guess < secret_number:
        return "🔻 Too low!"
    elif guess > secret_number:
        return "🔺 Too high!"
    else:
        return "Correct!"


def parse_guess(
    raw: str,
    min_val: int = 1,
    max_val: int = 100,
) -> tuple[int | None, Literal["ok", "invalid", "out_of_range"]]:
    stripped = raw.strip()
    if not (stripped.isascii() and stripped.isdigit()):
        return None, "invalid"
    value = int(stripped)
    if not min_val <= value <= max_val:
        return None, "out_of_range"
    return value, "ok"


def new_round(
    config: GameConfig | None = None,
    rng: Callable[[int, int], int] | None = None,
) -> RoundState:
    cfg = GameConfig() if config is None else config
    generator = random.randint if rng is None else rng
    secret_number = generator(cfg.min_val, cfg.max_val)
    return RoundState(secret_number=secret_number, config=cfg)


def submit_guess(state: RoundState, raw: str) -> GuessResult:
    if state.finished:
        return GuessResult(
            status="round_over",
            message="Round is already over.",
            guess=None,
            attempts=state.attempts,
            round_over=True,
            won=state.won,
        )

    value, parse_status = parse_guess(raw, state.config.min_val, state.config.max_val)
    if parse_status == "invalid":
        return GuessResult(
            status="invalid",
            message="❌ Please enter a valid number.",
            guess=None,
            attempts=state.attempts,
            round_over=False,
            won=False,
        )
    if parse_status == "out_of_range":
        return GuessResult(
            status="out_of_range",
            message=f"⚠️ Please enter a number between {state.config.min_val} and {state.config.max_val}.",
            guess=None,
            attempts=state.attempts,
            round_over=False,
            won=False,
        )

    assert value is not None
    state.attempts += 1
    message = check_guess(state.secret_number, value)
    if message == "Correct!":
        state.finished = True
        state.won = True
        return GuessResult(
            status="correct",
            message=message,
            guess=value,
            attempts=state.attempts,
            round_over=True,
            won=True,
        )

    status: GuessStatus = "too_low" if value < state.secret_number else "too_high"
    out_of_attempts = (
        state.config.max_attempts is not None
        and state.attempts >= state.config.max_attempts
    )
    if out_of_attempts:
        state.finished = True
        state.won = False
    return GuessResult(
        status=status,
        message=message,
        guess=value,
        attempts=state.attempts,
        round_over=out_of_attempts,
        won=False,
    )


def _parse_cli_args(argv: list[str] | None = None) -> GameConfig:
    parser = argparse.ArgumentParser(description="Play the Number Guessing Game.")
    parser.add_argument(
        "--difficulty",
        choices=("easy", "medium", "hard"),
        help="Difficulty preset (easy, medium, hard).",
    )
    parser.add_argument("--min", dest="min_val", type=int, help="Minimum secret number.")
    parser.add_argument("--max", dest="max_val", type=int, help="Maximum secret number.")
    parser.add_argument(
        "--max-attempts",
        dest="max_attempts",
        type=int,
        help="Maximum number of valid guesses per round.",
    )
    args = parser.parse_args(argv)
    base = DIFFICULTY_PRESETS[args.difficulty] if args.difficulty is not None else GameConfig()
    min_val = base.min_val if args.min_val is None else args.min_val
    max_val = base.max_val if args.max_val is None else args.max_val
    max_attempts = base.max_attempts if args.max_attempts is None else args.max_attempts
    try:
        return GameConfig(min_val=min_val, max_val=max_val, max_attempts=max_attempts)
    except ValueError as exc:
        parser.error(str(exc))


def play_game(config: GameConfig | None = None):
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(errors="replace")
        except (AttributeError, OSError, ValueError):
            pass

    cfg = GameConfig() if config is None else config
    while True:
        print("🎯 Welcome to the Number Guessing Game!")
        print(f"I'm thinking of a number between {cfg.min_val} and {cfg.max_val}.")

        state = new_round(cfg)

        while not state.finished:
            guess_input = input("Take a guess: ")
            result = submit_guess(state, guess_input)
            if result.status == "correct":
                print(
                    f"✅ {result.message} You guessed it in {result.attempts} attempts. Well done!"
                )
            elif result.round_over and not result.won:
                print(result.message)
                print(f"❌ Out of attempts! The secret number was {state.secret_number}.")
            else:
                print(result.message)

        play_again = input("Do you want to play again? (yes/no): ").strip().lower()
        if play_again in ['yes', 'y']:
            print("\n🔁 Starting a new game...\n")
        else:
            print("👋 Thanks for playing!")
            break


if __name__ == "__main__":
    play_game(_parse_cli_args())