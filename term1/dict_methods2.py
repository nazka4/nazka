games = {}
while True:
    key = input("enter key: ")
    value = input("enter value: ")
    games[key] = value
    command = input("do you want to continue? (y/n) ")
    if command == "y":
        continue
    else:
        break
for i in games:
    print(i,games[i])