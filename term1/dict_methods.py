#لیست: []
#دیکشنری: {}
#student = {"first_name":"john","last_name":"doe"}
#                ایتم دوم             ایتم اول.
#print(student["first_name"])
#print(student["last_name"])
#print(student.keys())    # کلید برابر است با فِرست نیم و لَست نیم و وَلیو برابر است با جوهن و دو.
#print(student.values())
# اگر بخواهیم یک ایتم به دیکشنری مون اضافه کنیم به صورت شکل زیر کد رو مینویسیم.
#student = {"first_name":"john","last_name":"doe"}
#student["age"] = "15"
#print(student)
# اگر بخواهیم همه ی ایتم ها رو برامون پرینت کند باید از کد زیر استفاده کنیم.
#student = {"first_name":"john","last_name":"doe"}
#print(student.items())
# برای اینکه بفهمیم تایپ استیودنت چی می باشد به صورت شکل زیر کد رو مینویسیم.
#student = {"first_name":"john","last_name":"doe"}
#print(type(student))
# bache ha dictionary rajebe bazi besazan
student = {"first_name":"john","last_name":"doe"}
age = input("Enter your age: ")
age = int(age)
student["age"] = age
print(student)
