with open("data.txt","a") as f:
    name = input("Enter your name: ")
    last = input("Enter your last name: ")
    age = input("How old are you? ")
    f.write(f"\n{name} {last} {age}")
# یکی از خاصیت های متود وید اینه که کد ها تموم شد خودش کلوز میشه.
