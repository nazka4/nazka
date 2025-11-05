def calculator(a,b,op):    # دِف مخفف دِفاین می باشد و برای تعریف تابع استفاده میشود.
    if op == "+":
        results = int(a)+int(b)
    elif op == "-":
        results = int(a)-int(b)
    elif op == "/":
        results = int(a)/int(b)
    elif op == "*":
        results = int(a)*int(b)
    return results    # برای استفاده از رِسالتس از رِتِرن استفاده میکنیم.
num1 = input("Enter num1: ")
num2 = input("Enter num2: ")
operation = input("Operation: ")
print(calculator(num1,num2,operation))