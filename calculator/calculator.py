print("=== MINI CALCULATOR===")

a = float(input("\nEnter first number: "))
b = float(input("Enter second number: "))

add = a + b
sub = a - b
mul = a * b
print("Addition: ", add)
print("Substraction: ", sub)
print("Multiplication: ", mul)
if b == 0:
    print("For Division: Cannot be divided by zero")
else:
    div = a / b
    print("Division: ", div)