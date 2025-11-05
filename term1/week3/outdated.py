# کلمه Exception در برنامه‌نویسی یعنی «استثنا» یا به زبان ساده‌تر:
# یک وضعیت یا رخدادی که در حین اجرای برنامه اتفاق می‌افتد و باعث می‌شود برنامه نتواند به طور عادی ادامه بدهد.
# بعد از اینکه یک اِکسسِپشن رخ داد، می‌توانیم آن را مدیریت کنیم (مثلاً با ترای و اِکسسِپت در پایتون) تا برنامه متوقف نشود و کنترل به دست ما بیاید.
months = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]
while True:
    date = input("Date: ")
    try:
        if "/" in date:
            m,d,y = date.split("/")
        elif "," in date:
            md,y = date.split(", ")
            m,d = md.split(" ")
            m = months.index(m)+1    # ایندکس ها یعنی ماه ها از صفر شروع نمیشه.
        if int(m) > 12 or int(d) > 31:
            raise ValueError    # اعلام خطا میکنه.
        
    except:
        pass    # پَس یعنی در نظر نگیر و لوپ رو ادامه بده.
    else:
        print(f"{int(y)}-{int(m):02}-{int(d):02}")
        break