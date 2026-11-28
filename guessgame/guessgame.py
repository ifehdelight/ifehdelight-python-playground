import random

number = int(input("Guess a number from 1 - 20: "))
secret_number = random.randint(1,20)

if number > secret_number:
    print("Too high")
elif number < secret_number:
    print("Too low")
print(secret_number)