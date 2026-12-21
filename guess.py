from collections.abc import Callable
from dataclasses import dataclass, field
import random
import sys
from typing import Literal

GuessStatus = Literal["invalid", "out_of_range", "too_low", "too_high", "correct"]


@dataclass(frozen=True)
class GameConfig:
    min_val: int = 1
    max_val: int = 100
    max_attempts: int | None = None

    def __post_init__(self) -> None:
        if self.min_val > self.max_val:
            raise ValueError("min_val must be less than or equal to max_val")
        if self.max_attempts is not None and self.max_attempts < 1:
            raise ValueError("max_attempts must be at least 1 when specified")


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
            status="correct" if state.won else "invalid",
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


def play_game():
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(errors="replace")
        except (AttributeError, OSError, ValueError):
            pass

    config = GameConfig()
    while True:
        print("🎯 Welcome to the Number Guessing Game!")
        print(f"I'm thinking of a number between {config.min_val} and {config.max_val}.")

        state = new_round(config)

        while not state.finished:
            guess_input = input("Take a guess: ")
            result = submit_guess(state, guess_input)
            if result.status == "correct":
                print(
                    f"✅ {result.message} You guessed it in {result.attempts} attempts. Well done!"
                )
            else:
                print(result.message)

        play_again = input("Do you want to play again? (yes/no): ").strip().lower()
        if play_again in ['yes', 'y']:
            print("\n🔁 Starting a new game...\n")
        else:
            print("👋 Thanks for playing!")
            break


if __name__ == "__main__":
    play_game()