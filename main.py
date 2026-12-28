# guessing game
import random

def rng():
    return random.randint(1,100)

if __name__ == "__main__":
    print("wassup bro")
    print("I have selected a number between 1 and 100.")
    print("Try to guess it or you lose")
 
    number = rng()
    attempts = 0
    max_attempts = 5

    while True:
        if attempts >= max_attempts:
            print(f"No shit sherlock, {max_attempts} you ran out of attempts. The number was {number}.")
            break

        guess = input("Enter your guess: ")
        attempts += 1

        try:
            guess = int(guess)
        except ValueError:
            print("Please enter a valid integer.")
            continue

        if guess < 1 or guess > 100:
            print("Your guess must be between 1 and 100.")
            continue

        if guess < number:
            print("Too low  Try again.")
        elif guess > number:
            print("Too high Try again.")
        else:
         print(f" Aight you got that right bra {number} in {attempts} attempts.")
        break