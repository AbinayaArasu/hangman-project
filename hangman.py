import random

# Step 1: List of words
words = ["apple", "tiger", "table", "chair", "water"]

# Step 2: Randomly choose a word
word = random.choice(words)

# Step 3: Create empty guessed letters
guessed = ["_"] * len(word)

# Step 4: Number of wrong guesses allowed
attempts = 6

print("Welcome to Hangman Game!")

# Step 5: Game loop
while attempts > 0 and "_" in guessed:

    print("\nWord:", " ".join(guessed))
    guess = input("Enter a letter: ")

    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                guessed[i] = guess
        print("Correct guess!")
    else:
        attempts -= 1
        print("Wrong guess! Attempts left:", attempts)

# Step 6: Result
if "_" not in guessed:
    print("\n🎉 You won! The word was:", word)
else:
    print("\n❌ You lost! The word was:", word)