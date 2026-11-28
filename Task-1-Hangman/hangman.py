
import random

# ASCII Hangman stages
HANGMAN_STAGES = [
    """
     +---+
     |   |
         |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
     |   |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|   |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
    =========
    """
]

WORDS = [
    "python", "computer", "developer",
    "programming", "artificial", "technology",
    "software", "database", "machine"
]


def play_hangman():

    secret_word = random.choice(WORDS).upper()
    guessed_letters = set()
    wrong_guesses = 0
    max_attempts = 6

    print("\n===== WELCOME TO HANGMAN =====")

    while wrong_guesses < max_attempts:

        print(HANGMAN_STAGES[wrong_guesses])

        display_word = " ".join(
            letter if letter in guessed_letters else "_"
            for letter in secret_word
        )

        print("Word:", display_word)
        print("Wrong attempts:", wrong_guesses, "/", max_attempts)

        if all(letter in guessed_letters for letter in secret_word):
            print("\nCongratulations! You guessed the word:", secret_word)
            print("YOU WON!")
            return

        guess = input("\nGuess a letter: ").strip().upper()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single alphabet letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter. Try another!")
            continue

        guessed_letters.add(guess)

        if guess in secret_word:
            print("Correct guess!")
        else:
            wrong_guesses += 1
            print("Wrong guess!")

    print(HANGMAN_STAGES[wrong_guesses])
    print("\nGAME OVER!")
    print("The correct word was:", secret_word)


if __name__ == "__main__":
    play_hangman()
