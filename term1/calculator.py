name = input("What is your name? ")
greet = f"Hi! {name}"
print(greet)
numbers = input("Enter two numbers: ")
a,b = numbers.split()
operation = input("Enter operation(+,-,*,/):")
a = int(a)
b = int(b)
if operation == "+":
    print(a+b)
elif operation == "*":
    print(a*b)
elif operation == "-":
    print(a-b)
elif operation == "/":
    print(a/b)
elif operation == "**":
    print(a**b)
else:
    print("invalid input")