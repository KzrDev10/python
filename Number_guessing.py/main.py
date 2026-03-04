import random
from art import logo


print(logo)
print("Welcome to the Number Guessing Game! \nI'm thinking of a number between 1 and 100")
difficulty = input("Choose your difficulty. Type 'easy' or 'hard': ")

C_Number = random.randint(1,100)


if difficulty == 'easy':
    attempts = 10
else: 
    attempts = 5



print(f"You have {attempts} attempts remaining to guess the number.")
while attempts > 0:
    try:
        Guess =int(input("Make your Guess: "))
        if Guess > C_Number:
            print("Too high")
            attempts -= 1
            print(f"You have {attempts} attempts remaining to guess the number.\n")
        elif Guess < C_Number:
            print("Too low")
            attempts -= 1
            print(f"You have {attempts} attempts remaining to guess the number.\n")
        elif Guess == C_Number  :
            print(f"You got it! The answer was {C_Number}")
            break
    except ValueError:
            print("Invalid input. Please enter a number.")        

if attempts == 0:
    print(f"You've run out of guesses, you lose. The number was {C_Number}")
    