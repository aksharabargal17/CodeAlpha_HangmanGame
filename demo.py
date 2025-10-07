import random

# Predefined list of 5 words
word_list = ["python", "engineer", "college", "project", "hangman"]

# Randomly choose a word
word = random.choice(word_list)

# Create a list of underscores for the hidden word
hidden_word = ["_"] * len(word)

# Maximum number of incorrect guesses allowed
max_attempts = 6
attempts = 0

# Store the letters guessed by player
guessed_letters = []

print("🎯 Welcome to Hangman!")
print("Guess the word, one letter at a time.")
print("You have", max_attempts, "incorrect guesses allowed.")
print(" ".join(hidden_word))

# Game loop
while attempts < max_attempts and "_" in hidden_word:
    guess = input("\nEnter a letter: ").lower()

    # Check for valid input
    if len(guess) != 1 or not guess.isalpha():
        print("❌ Please enter a single letter.")
        continue

    # Check if already guessed
    if guess in guessed_letters:
        print("⚠️ You already guessed that letter.")
        continue

    # Add to guessed letters
    guessed_letters.append(guess)

    # Check if guess is in the word
    if guess in word:
        print("✅ Good guess!")
        for i in range(len(word)):
            if word[i] == guess:
                hidden_word[i] = guess
    else:
        print("❌ Wrong guess!")
        attempts += 1

    print("\nWord:", " ".join(hidden_word))
    print("Guessed letters:", ", ".join(guessed_letters))
    print("Remaining attempts:", max_attempts - attempts)

# End of game
if "_" not in hidden_word:
    print("\n🎉 Congratulations! You guessed the word:", word)
else:
    print("\n💀 Game Over! The word was:", word)
