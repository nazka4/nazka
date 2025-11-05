import os
file = input("Enter a file to check: ")
if os.path.exists(file):    #path:یعنی راه. #exists:یعنی وجود داشتن.
    f = open(file,"r")
    file = f.readlines()
    for i in file:
        print(i)
else:
    print("file does not exist")