import random

secret_number = random.randint(1,20)

while True:
    guess = int(input("Guess a number from 1 - 20: "))
    
    if guess > secret_number:
        print("Too high")
    elif guess < secret_number:
        print("Too low")
    else:
        print(f"You choose {guess}, the secret number is {secret_number}")
        break