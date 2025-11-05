#method index:
# اگر بخواهیم استرینگی را پرینت کنیم باید شماره پلاکش را بنویسیم تا استرینگ پرینت شود.
#ایندکس از پلاک صفر شروع می شود.
#students = ["kanaz","katrin","ane","anastazia","lora","ane"]
#print(students[4])

#در این لیست تعداد ایندکس ها شش تاست و تعداد لن ها پنج تاست.

#method len:
# اگر بخواهیم تعداد کلمات یا استرینگ را داخل لیست پیدا کنیم باید از لِن استفاده کنیم.
# لِن از پلاک صفر شروع نمی شود.
#students = ["kanaz","katrin","ane","anastazia","lora","ane"]
#print(len(students))

#method count:
# اگر بخواهیم تعداد استرینگ های که تکراری هستند را پیدا کنیم از کاونت استفاده میکنیم.
#students = ["kanaz","katrin","ane","anastazia","lora","ane"]
#print(students.count("ane"))

#method append:
# اگر بخواهیم یک استرینگ را به لیست اضافه کنیم باید از اپند استفاده کنیم.
# اپند استرینگ یا کلمه را به اخر لیست اضافه میکند.
#students = ["kanaz","katrin","ane","anastazia","lora","ane"]
#students.append("neora")
#print(students)

#method insert:
# اگر بخواهیم یک استرینگ را در جای دلخواه به لیست اضافه کنیم از اینزرت استفاده میکنیم.
# اینزرت استرینگ یا کلمه را در جای انتخابی(دلخواه) اضافه میکند.
#students = ["kanaz","katrin","ane","anastazia","lora","ane"]
#students.insert(4,"neora") # یعنی نِوُرا در ایندکس چهار قرار میگیره و ایندکس لورا در ایندکس پنج قرار میگیره.
#print(students)

#method remove:
# اگر بخواهیم عنصر را بر اساس مقدار حذف کنیم و مطمئن هستیم که مقدار در لیست وجود دارد از رِموو استفاده میکنیم.
#students = ["kanaz","katrin","ane","anastazia","lora","ane"]
#students.remove("kanaz")
#print(students)

#method pop:
# اگر بخواهیم عنصر را بر اساس موقعیت (ایندکس) حذف کنیم یا به مقدار حذف‌شده نیاز داریم از پاپ استفاده میکنیم.
#students = ["kanaz","katrin","ane","anastazia","lora","ane"]
#students.pop(4)    #print(students.pop(4)) اگر اینجوری بنویسیم پلاکی که برای حذف کردن انتخاب کردیم رو در خروجی میاورد.
#print(students)

# نکته مهم: اگر برای پاپ ایندکس مشخص نکنیم اخرین ایندکس یا پلاک حذف می شود.
#students = ["kanaz","katrin","ane","anastazia","lora","ane"]
#students.pop()
#print(students)
# نکته مهم: پاپ سه قابلیت دارد یکی ایندکس یا پلاک مشخصی رو پرینت میکنه دو اخرین ایندکس یا پلاک لیست رو حذف میکنه سه اون ایندکس یا پلاکی که میخواهیم حذف شود را پرینت میکند.

# برای اینکه بخواهیم تایپ متن مون رو مشخص کنیم از کد زیر استفاده میکنیم.
#students = ["kanaz","katrin","ane","anastazia","lora","ane"]
#print(type(students))

#method slice:
# اگر بخواهیم  ایندکسی تا ایندکس انتخابی دیگر را پرینت کنیم باید از اسلایس استفاده کنیم.
#students = ["kanaz","katrin","ane","anastazia","lora","ane"]
#print(students[4:])

#یا

#students = ["kanaz","katrin","ane","anastazia","lora","ane"]
#print(students[1:4])

#یا

#students = ["kanaz","katrin","ane","anastazia","lora","ane"]
#print(students[:4])

#یا
# از راست میشمارد.
#students = ["kanaz","katrin","ane","anastazia","lora","ane"]
#print(students[-4])

#یا

#students = ["kanaz","katrin","ane","anastazia","lora","ane"]
#print(students[-4:])

#method delete:
# اگر بخواهیم کل لیست یا یک ایندکسی رو حذف بکنیم از دِلیت استفاده میکیم.
#students = ["kanaz","katrin","ane","anastazia","lora","ane"]
#del students
#print(students)

#یا

#students = ["kanaz","katrin","ane","anastazia","lora","ane"]
#del students[4]
#print(students)