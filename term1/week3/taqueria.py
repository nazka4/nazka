menu = {
    "Baja Taco": 4.25,
    "Burrito": 7.50,
    "Bowl": 8.50,
    "Nachos": 11.00,
    "Quesadilla": 8.50,
    "Super Burrito": 8.50,
    "Super Quesadilla": 9.50,
    "Taco": 3.00,
    "Tortilla Salad": 8.00
}
total = 0
while True:
    try:
        food = input("item: ").title() # یعنی حرف اول هر کلمه ای رو بزرگ میکنه.
        price = menu[food]
        if food in menu:
            total += price # \n یعنی برو خط بعدی.
            print(f"Total: ${total:.2f}") # 2f یعنی با دو رقم اعشار حسابش کن.
            # f معنی float میدهد. # float:عدد صحیح.
            # .2f:یعنی عدد به صورت گرد شده با دو رقم اعشار نمایش داده می‌شه.
            # .of:یعنی عدد رو به صورت عدد صحیح (بدون اعشار) نمایش داده می‌شه.
    except EOFError:
        break
    except KeyError:
        continue