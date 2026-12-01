import random

# Predefined list of words
words = ["python", "computer", "programming", "developer", "algorithm"]

# Select a random word
word = random.choice(words)

# Game settings
max_attempts = 6
wrong_attempts = 0
guessed_letters = []

# Display hidden word
display_word = ["_"] * len(word)

print("=================================")
print("       🎮 HANGMAN GAME")
print("=================================")
print("Guess the hidden word!")
print(f"You have {max_attempts} wrong attempts.\n")

while wrong_attempts < max_attempts and "_" in display_word:

    print("Word:", " ".join(display_word))

    if guessed_letters:
        print("Guessed letters:", ", ".join(guessed_letters))

    guess = input("Enter a letter: ").lower().strip()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("⚠️ Please enter only one alphabet letter.\n")
        continue

    # Check if already guessed
    if guess in guessed_letters:
        print("⚠️ You already guessed that letter.\n")
        continue

    guessed_letters.append(guess)

    # Check letter
    if guess in word:
        print("✅ Correct guess!\n")

        for i in range(len(word)):
            if word[i] == guess:
                display_word[i] = guess

    else:
        wrong_attempts += 1
        remaining = max_attempts - wrong_attempts

        print("❌ Wrong guess!")
        print(f"Remaining attempts: {remaining}\n")


# Game result
if "_" not in display_word:
    print("=================================")
    print("🎉 Congratulations! You won!")
    print("Word:", word)
    print("=================================")

else:
    print("=================================")
    print("💀 Game Over!")
    print("The correct word was:", word)
    print("=================================")