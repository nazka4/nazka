with open("animals.txt","a") as file:
    animal = input("Enter animal: ")
    bread = input("Enter bread: ")
    file.write(f"\n{animal} {bread}")