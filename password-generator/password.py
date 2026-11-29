from random import choice
import string

characters = string.ascii_letters + string.digits + string.punctuation

length = int(input("How long do you want your passwrod to be: "))

password = "".join(choice(characters) for _ in range(length))

print(f"Your password is {password}")