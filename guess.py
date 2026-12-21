import random
import sys

def check_guess(secret_number, guess):
    if guess < secret_number:
        return "🔻 Too low!"
    elif guess > secret_number:
        return "🔺 Too high!"
    else:
        return "Correct!"

def play_game():
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(errors="replace")
        except Exception:
            pass

    while True:
        print("🎯 Welcome to the Number Guessing Game!")
        print("I'm thinking of a number between 1 and 100.")
        
        secret_number = random.randint(1, 100)
        guess = None
        attempts = 0

        while True:
            guess_input = input("Take a guess: ")

            if not (guess_input.isascii() and guess_input.isdigit()):
                print("❌ Please enter a valid number.")
                continue

            guess = int(guess_input)
            if not 1 <= guess <= 100:
                print("⚠️ Please enter a number between 1 and 100.")
                continue
            attempts += 1

            result = check_guess(secret_number, guess)
            print(result if result != "Correct!" else f"✅ {result} You guessed it in {attempts} attempts. Well done!")

            if result == "Correct!":
                break

        play_again = input("Do you want to play again? (yes/no): ").strip().lower()
        if play_again in ['yes', 'y']:
            print("\n🔁 Starting a new game...\n")
        else:
            print("👋 Thanks for playing!")
            break

if __name__ == "__main__":
    play_game()