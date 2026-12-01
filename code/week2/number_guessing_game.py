import random

def get_guess(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a whole number.")

secret_number = random.randint(1, 100)

guess = get_guess("Guess a number from 1 to 100: ")

guesses = 1

while guess != secret_number:
    if guess < secret_number:
        print("Too low.")
    else:
        print("Too high.")

    guess = get_guess("Guess again: ")
    guesses += 1

print("Correct!")
print(f"You guessed it in {guesses} guesses.")