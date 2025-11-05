expression = input("Expression: ")
x,y,z = expression.split()
x = float(x)
z = float(z)
if y == "+":
    print(x+z) #یا print(float(x)+float(z))
elif y == "-":
    print(x-z) #یا print(float(x)-float(z))
elif y == "*":
    print(x*z) #یا print(float(x)*float(z))
elif y == "/":
    print(x/z) #یا print(float(x)/float(z))