secret_number = 57
guess_count = 0

guess = int(input("guess a number: "))
guess_count += 1
while guess != secret_number:
    guess = int(input("guess again: "))
    guess_count += 1

    print("you got it!")
    print(f"and it only took you {guess_count}guesses.")