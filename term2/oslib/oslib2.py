#import os
#os.remove("information.txt")
#یا.
import os
file = input("Enter a file you want to delete: ")
if os.path.exists(file):
    os.remove(file)
else:
    print("file does not exist")