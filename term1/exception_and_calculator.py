# پروژه ماشین حساب با ترای و اکسسِپت:
while True:
        try:
            a = int(input("number1: "))
            b = int(input("number2: "))
            option = input("Enter your option (+, -, *, / or exit): ")
            if option == "+":
                 print(a+b)
            elif option == "-":
                 print(a-b)
            elif option == "*":
                 print(a*b)
            elif option == "/":
                 print(a/b)
            elif option == "exit":
                 print("you are exit!")
                 break
            else:
                 print("you entered the option incorrectly")
                 continue
        except ValueError:
             print("number1 or number2 is not number,pleas again!")
             continue
        except ZeroDivisionError:
             print("division by zero is not allowed!")
             continue