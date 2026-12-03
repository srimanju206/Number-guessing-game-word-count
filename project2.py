import random
import string
from collections import Counter


# Best score for the current session
best_score = 0


# Number Guessing Game
def number_guessing_game():
    global best_score

    print("\n===== NUMBER GUESSING GAME =====")
    print("Guess a number between 1 and 100!")
    print("You have 10 attempts.")

    secret_number = random.randint(1, 100)
    max_attempts = 10
    attempts = 0
    wrong_guesses = 0

    while attempts < max_attempts:
        try:
            guess = int(input("\nEnter your guess: "))

            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.")
                continue

            attempts += 1

            if guess == secret_number:
                print("\nCongratulations! You guessed correctly!")
                break

            elif guess < secret_number:
                print("Too low! Try again.")
                wrong_guesses += 1

            else:
                print("Too high! Try again.")
                wrong_guesses += 1

            print(f"Attempts used: {attempts}/{max_attempts}")

        except ValueError:
            print("Invalid input! Please enter a whole number.")

    else:
        print("\nGame Over! You have used all attempts.")
        print(f"The correct number was: {secret_number}")

    score = max(0, 100 - (wrong_guesses * 10))

    if attempts == max_attempts and secret_number != guess:
        print("You did not win this round.")

    print("\n----- GAME RESULTS -----")
    print(f"Total attempts: {attempts}")
    print(f"Wrong guesses: {wrong_guesses}")
    print(f"Your score: {score}")

    if score > best_score:
        best_score = score

    print(f"Best score: {best_score}")


# Word Counter
def count_words(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            text = file.read().lower()

    except FileNotFoundError:
        print(f"\nFile not found: {path}")
        print("Please create sample.txt in the project folder.")
        return None

    text = text.translate(
        str.maketrans("", "", string.punctuation)
    )

    words = text.split()

    return Counter(words)


def word_counter():
    print("\n===== WORD COUNTER =====")

    filename = "sample.txt"

    counts = count_words(filename)

    if counts is None:
        return

    total_words = sum(counts.values())
    unique_words = len(counts)

    print("\n----- WORD COUNT RESULTS -----")
    print(f"Total words: {total_words}")
    print(f"Unique words: {unique_words}")

    if total_words == 0:
        print("\nThe file is empty. No words to count.")
        return

    print("\nTop 10 Most Common Words:")
    print("-" * 25)
    print(f"{'Word':<15}{'Count':>5}")
    print("-" * 25)

    for word, count in counts.most_common(10):
        print(f"{word:<15}{count:>5}")

    print("-" * 25)


# Main Menu
def main():
    print("\n================================")
    print("     PROJECT 02 - PYTHON")
    print(" Number Guessing Game & Word Counter")
    print("================================")

    while True:
        print("\n========== MAIN MENU ==========")
        print("1. Play Number Guessing Game")
        print("2. Count Words in a File")
        print("3. Quit")
        print("===============================")

        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            number_guessing_game()

        elif choice == "2":
            word_counter()

        elif choice == "3":
            print("\nThank you for using Project 02!")
            print("Goodbye!")
            break

        else:
            print("\nInvalid choice! Please select 1, 2, or 3.")


# Run the program
if __name__ == "__main__":
    main()