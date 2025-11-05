products = ["iphone 15","xiaomi poco","samsung s24","galaxy note 4"]    #محصولات
price = [80000000,25000000,75000000,82000000]    #قیمت
picked = []    #انتخاب شده
greet = "Hi! Welcome to our shop!"    #خوشامدگویی
cart = 0    #سبد خرید
for i in products:
    print(i,"price:",price[products.index(i)])
while True:
    order = input("Enter your order: ")    #ورودی سفارش
    if order in products:
        print("Done!")
        picked.append(order)
        cart += price[products.index(order)]
    else:
        print("sorry this item is not available right now! ")
    
    command = input("Do you want to continue? (y/n): ")
    if command == "y":
        continue
    else:
        break
if cart >0:
    print("chosen products: ")
    for i in picked:
        print(i)
    print("Total:",cart)    #توتال یعنی جمع.
    final = input("1.pay 2.cancel: ")    #پَی: پرداخت,کنسل:لغو.
    if final == "pay":
        print("Thanks for your purchase")    #از خرید شما متشکریم.
    else:
        print("payment cancelled")    #پرداخت لغو شد.