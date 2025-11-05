import os
name_list = []
while True:
    name = input("enter name: ")
    name_list.append(name)
    command = input("continue? (Y/N) ")
    if command.lower() == "y":
        continue
    else:
        os.system("cls")
        break
for i in sorted(name_list): #sorted:اسم هارو به ترتیب حروف الفبا مینویسه.
    print(i)