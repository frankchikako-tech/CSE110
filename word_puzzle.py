import random
# List of possible secret words
words = ["python", "banana", "guitar", "laptop", "flower", "castle"]

# Choose a random secret word
secret = random.choice(words)
guess_count = 0

print("Welcome to the guessing game!")
print("The secret word has", len(secret), "letters.")
print("_" * len(secret))

while True:
    guess = input("Enter your guess: ")
    guess_count = guess_count+ 1

    # Check length
    if len(guess) != len(secret):
        print("Your guess must have", len(secret), "letters.")
        continue

    # Correct guess
    if guess.lower() == secret:
        print("Correct! You guessed the word in", guess_count, "tries.")
        break

    # Build hint
    hint = ""
    for i in range(len(secret)):
        if guess[i].lower() == secret[i]:
            hint += guess[i].upper()     # Exact letter match
        elif guess[i].lower() in secret:
            hint += guess[i].lower()     # Right letter, wrong spot
        else:
            hint += "_"                  # Not in word

    print("Hint:", hint)