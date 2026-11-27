print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 100.")
print("You have 5 chances to guess the correct number.")
print("\n")
print("Please select a difficulty level:")
print("1. Easy (10 chances)")
print("2. Medium (5 chances)")
print("3. Hard (3 chances)")
input_difficulty = input("Enter your choice (1-3): ")
if input_difficulty == "1":
    chances = 10
elif input_difficulty == "2":
    chances = 5
elif input_difficulty == "3":
    chances = 3
else:
    print("Invalid choice. Defaulting to Medium difficulty.")
    chances = 5

import random
number_to_guess = random.randint(1, 100)

print(f"I'm thinking of a number between 1 and 100. You have {chances} chances to guess it!")

input_guess = input("Enter your guess: ")

while chances > 0:
    if not input_guess.isdigit():
        print("Please enter a valid number.")
        input_guess = input("Enter your guess: ")
        continue

    guess = int(input_guess)

    if guess < 1 or guess > 100:
        print("Your guess is out of bounds. Please guess a number between 1 and 100.")
    elif guess < number_to_guess:
        print(f"Incorrect! The number is higher than {guess}.")
    elif guess > number_to_guess:
        print(f"Incorrect! The number is lower than {guess}.")
    else:
        print(f"Congratulations! You've guessed the correct number in {5 - chances} attempts.")
        break

    chances -= 1
    if chances > 0:
        print(f"You have {chances} chances left.")
        input_guess = input("Enter your next guess: ")
    else:
        print(f"Sorry, you've run out of chances. The correct number was {number_to_guess}.")

play_again = input("Would you like to play again? (yes/no): ")
if play_again == "yes":
    exec(open("numguessgame.py").read())
else:
    print("Thank you for playing! Goodbye!")
