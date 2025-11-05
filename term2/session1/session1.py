#open("حالت باز کردن","اسم فایل با پسوند")
#مثال اول
#file = open("student.txt","r")
#lines = file.readlines()
#for item in lines:
#print(item)

#مثال دوم
file = open("student.txt","a")
while True:
    user = input("enter new student name: ")
    if user == "exit":
        break
    else:
        file.write(f"\n{user}")
        continue
file.close()