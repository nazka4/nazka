grocery = {}
while True:
    try:
        item = input().upper()
        if item in grocery:
            grocery[item] += 1    # یعنی مقدار وَلیو مربوط به کلید آیتم داخل دیکشنری گروسِری رو یکی زیاد می‌کنه.
        else:
            grocery[item] = 1
    except(EOFError,KeyError):
        for key in sorted(grocery):
            print(grocery[key], key)
        break
# متد گِت روی دیکشنری ها(دیکت)استفاده میشه.
# این متد بهت کمک می‌کنه از دیکشنری مقدار یک کلید رو بگیری بدون اینکه خطا بخوری.