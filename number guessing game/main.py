import random

print("=" * 40)
print("     NUMBER GUESSING GAME")
print("=" * 40)

secret_number = random.randint(1, 100)
attempts = 0

print("I have selected a number between 1 and 100.")

while True:
    try:
        guess = int(input("Enter your guess: "))
        attempts += 1

        if guess < secret_number:
            print("Too Low! Try Again.\n")

        elif guess > secret_number:
            print("Too High! Try Again.\n")

        else:
            print("\nCongratulations!")
            print("You guessed the correct number.")
            print(f"Total Attempts: {attempts}")
            break

    except ValueError:
        print("Please enter a valid integer.\n")