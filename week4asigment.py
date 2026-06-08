print("Welcome to the word guessing game!")

secret_word = "mosiah"
guess = ""
guess_count = 0

hint = "_ " * len(secret_word)
print("Your hint is:", hint)

while guess != secret_word:
    guess = input("What is your guess? ").lower()
    guess_count += 1

    if len(guess) != len(secret_word):
        print("Sorry, the guess must have the same number of letters as the secret word.")
    else:
        hint = ""

        for i in range(len(secret_word)):
            if guess[i] == secret_word[i]:
                hint += guess[i].upper() + " "
            elif guess[i] in secret_word:
                hint += guess[i].lower() + " "
            else:
                hint += "_ "

        print("Your hint is:", hint)

print("Congratulations! You guessed it!")
print(f"It took you {guess_count} guesses.")