import random


def play_high_low(min_val: int = 1, max_val: int = 100) -> None:
    target = random.randint(min_val, max_val)
    valid_guesses = 0
    invalid_guesses = 0

    print(f"I'm thinking of a number between {min_val} and {max_val}.")

    while True:
        raw_input = input("Enter your guess: ").strip()

        # Reject empty strings, decimals, or non-integer text
        try:
            guess = int(raw_input)
        except ValueError:
            invalid_guesses += 1
            print(f"Invalid input: '{raw_input}' is not a valid integer.")
            continue

        # Reject integers outside [min_val, max_val]
        if guess < min_val or guess > max_val:
            invalid_guesses += 1
            print(f"Out of range: please enter a number from {min_val} to {max_val}.")
            continue

        # Valid guess
        valid_guesses += 1

        if guess > target:
            print("Too high!")
        elif guess < target:
            print("Too low!")
        else:
            print(f"\nCorrect! You guessed {target}.")
            print(f"Valid guesses: {valid_guesses}")
            print(f"Invalid guesses: {invalid_guesses}")
            break


if __name__ == "__main__":
    play_high_low()
