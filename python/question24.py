import random

number = random.randint(1, 100)

while True:
    guess = int(input("Guess the number (1-100): "))

    if guess == number:
        print(" Correct! You guessed the number.")
        break
    elif guess < number:
        print("Too low! Thoda bada number guess karo.")
    else:
        print("Too high! Thoda chhota number guess karo.")