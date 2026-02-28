import random

while True:
    number = random.randint(1, 100)
    attempts = 0
    max_attempts = 5

    print("\nWelcome to Number Guessing Game!")
    print("Guess a number between 1 and 100")
    print(f"You have {max_attempts} attempts. Good luck!")

    while attempts < max_attempts:
        guess = int(input("Enter your guess: "))
        attempts += 1

        if guess < number:
            print("Too low! Try again.")
        elif guess > number:
            print("Too high! Try again.")
        else:
            print(f"🎉 Correct! You guessed it in {attempts} attempts.")
            break
    else:
        print(f" Out of attempts! The number was {number}.")

    play_again = input("Do you want to play again? (yes/no): ").lower()
    if play_again != "yes":
        print("Thanks for playing! Bye ")
        break
