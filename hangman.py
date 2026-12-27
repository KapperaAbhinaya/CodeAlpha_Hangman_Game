
import random

# Step 1: Create a list of words
words = ["python", "computer", "apple", "science", "program"]

# Step 2: Select a random word
word = random.choice(words)

# Step 3: Store guessed letters
guessed_letters = []

# Step 4: Set maximum attempts
max_attempts = 6
wrong_attempts = 0

print("Welcome to Hangman Game!")

# Step 5: Start the game
while wrong_attempts < max_attempts:

    display_word = ""

    # Display guessed and hidden letters
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Remaining attempts:", max_attempts - wrong_attempts)

    # Check winning condition
    if all(letter in guessed_letters for letter in word):
        print("Congratulations! You won!")
        print("The word is:", word)
        break

    # Get letter from user
    guess = input("Guess a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Enter only one alphabet!")
        continue

    # Check repeated letter
    if guess in guessed_letters:
        print("You already guessed this letter!")
        continue

    guessed_letters.append(guess)

    # Check correct or wrong guess
    if guess in word:
        print("Correct guess!")
    else:
        wrong_attempts += 1
        print("Wrong guess!")

# Step 6: Display losing message
if wrong_attempts == max_attempts:
    print("\nGame Over!")
    print("The correct word was:", word)
