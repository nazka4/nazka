#while True:
#    print("Hello World!")
# برای استاپ کردن از کنترل + سی + اِنتِر استفاده میکنیم.
#while True:
#    print("Hello World!")
#    break
# وقتی از بریک استفاده میکنیم فقط یک بار تکرار می شود.
#while True:
#    name = input("what is your name? ")
#    command = input("do you want to continue? (y/n) ")
#    if command == "y":
#        continue    # حلقه رو ادامه بده.    continue  متضاد با break.
#    else:
#        break
# در حلقه ها باید ایندنتلورها(فاصله ها) رو رعایت کنیم.

# ساخت منوی رستوران:
pizza = 80
pasta = 58
burger = 45
sandwich = 35
steak = 90
fried_chicken = 28
french_fries = 15
soorat_hesab = 0
while True:
    order = input("Enter your order: ")
    if order == "pizza":
        soorat_hesab += pizza    # یا.    #soorat_hesab = soorat_hesab + pizza
    elif order == "pasta":
        soorat_hesab += pasta
    elif order == "burger":
        soorat_hesab += burger
    elif order == "sandwich":
        soorat_hesab += sandwich
    elif order == "steak":
        soorat_hesab += steak
    elif order == "fried_chicken":
        soorat_hesab += fried_chicken
    elif order == "french_fries":
        soorat_hesab += french_fries
    else:
        print("invalid order")
    command = input("do you want to continue? (y/n) ")
    if command == "y":
        continue
    else:
        break
print("soorat_hesab:",soorat_hesab)