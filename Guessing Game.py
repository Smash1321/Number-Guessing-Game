import random

print(" ")

print("Welcome to the number guessing game.")
print("You are only allowed to choose your tries below 5 or exactly 5.")
print("The numbers are between 1 and 10.")

print(" ")

number = random.randint(1, 10)
lives = int(input("Enter the number of tries you can guess the number in: "))

print(" ")

while True:
    guess = int(input("Enter your guess: "))
    close = abs(guess - number)

    if lives == 0:
        print("You can't guess the number in the number of tries you choose.")
        print("Try again!")
        break

    if lives > 5:
        print("Please keep you tries below 5 or exactly 5.")
        break

    if guess == number:
        print("You guessed the correct number.")
        break
    elif close <= 2:
        print("You are close to the number to be guessed.")
        lives = lives - 1
    elif guess < number:
        print("Your guess is lesser than the number to be guessed.")
        lives = lives - 1
    elif guess > number:
        print("Your number is higher than the number to be guessed.")
        lives = lives - 1



