#snake_case = john_doe
#snake_case = harry_potter
# اگر بخواهیم کلمات بالا را به صورت کَمِل کَیس بنویسیم به جای خط فاصله یا فاصله حرف اول کلمه دوم رو بزرگ مینویسیم.
#camelcase = johnDoe
#camelcase = harryPotter
# اسنیک کَیس یعنی به جای حرف بزرگ از آندِراِسکور استفاده میکنیم.
camel = input("camelcase: ")
for i in camel:
    if i.isupper():
        camel = camel.replace(i,"_"+i.lower())
        print(camel)