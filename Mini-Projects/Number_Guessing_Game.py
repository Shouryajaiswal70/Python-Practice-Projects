
# Number Guessing Game

import random

number = random.randint(1, 25)

print("Welcome to the Game!")
print("Choose a number between 1 and 25.")
print("You have only 3 chances.\n")

for i in range(3):
    try:
        guess = int(input("Guess your number: "))

        if guess < 1 or guess > 25:
            print("Choose a number between 1 and 25.")
            continue

        if guess == number:
            print("You won!")
            break

        elif guess > number:
            print("Too High!")

        else:
            print("Too Low!")

        print("Chances remaining:", 2 - i, "\n")

    except ValueError:
        print("Please enter a valid number.\n")

else:
    print("You lost!")

print("Actual number was:", number)
