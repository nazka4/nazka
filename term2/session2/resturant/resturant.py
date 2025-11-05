food = input("Enter a food: ")
f = open("resturant.txt","r")
lines = f.readlines()
f.close()
status = False
for i in range(len(lines)): # تابع len() تعداد آیتم‌های موجود در لیست لاینز را برمی‌گرداند.
    product,price,number = lines[i].strip().split(",")
    if product == food and int(number) > 0:
        status = True
        print(price)
        print(number)