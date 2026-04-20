import random
import string

print("Hello, how are you?")
name = input("Enter your name:").strip()
surname = input("Enter your surname:").strip()
age = int(input("Enter your age: "))

full_name = f"{name} {surname}"
print(f"Welcome, {full_name}. You are {age} years old.")

# Difficulty settings
DIFFICULTIES = {
    "1": ("Easy", 10),
    "2": ("Medium", 7),
    "3": ("Hard", 5),
}

def get_hint(guess, secret):
    if guess == secret:
        return "Correct!"
    elif guess < secret:
        return "The letter is later in the alphabet"
    else:
        return "The letter is earlier in the alphabet"


def play_round(name, attempts):
    secret = random.choice(string.ascii_lowercase)
    guesses_left = attempts

    print("\nI picked a letter between A and Z.")

    while guesses_left > 0:
        guess = input(f"Guess a letter ({guesses_left} left): ").lower().strip()

        if len(guess) != 1 or guess not in string.ascii_lowercase:
            print("Enter a single letter (A-Z).")
            continue

        if guess == secret:
            print(f"Correct, {name}. The letter was '{secret.upper()}'.")
            return True

        guesses_left -= 1
        print(get_hint(guess, secret))

    print(f"Out of attempts. The letter was '{secret.upper()}'.")
    return False


def choose_difficulty():
    print("\nChoose difficulty:")
    print("1 - Easy (10 tries)")
    print("2 - Medium (7 tries)")
    print("3 - Hard (5 tries)")

    choice = input("Enter choice (1-3): ").strip()

    if choice not in DIFFICULTIES:
        print("Defaulting to Easy.")
        choice = "1"

    return DIFFICULTIES[choice]


def main():
    streak = 0
    best_streak = 0

    while True:
        label, attempts = choose_difficulty()
        print(f"\nYou chose {label} mode.")

        win = play_round(full_name, attempts)

        if win:
            streak += 1
            best_streak = max(best_streak, streak)
        else:
            streak = 0

        print(f"\nStreak: {streak} | Best: {best_streak}")

        again = input("Play again? (yes/no): ").lower()
        if again != "yes":
            break

    print(f"\nThanks for playing, {full_name}!")


if __name__ == "__main__":
    main()