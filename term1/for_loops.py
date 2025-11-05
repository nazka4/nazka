#for i in range(10):    # آی یک کتابخانه است.
#    print(i)

#for i in range(4,10):
#    print(i)

# اخرین عدد چند تایی پرینت کردن رو مشخص میکنه.
# در واقع عدد هایی رو استپ میکند.
#for i in range(4,10,4):    # خروجی: 4,8.
#    print(i)

# وقتی میخوایم عددی رو به عقب برامون پرینت کنه باید عدد استپش رو هم بزاریم.
# و باید اون عدد منفی باشه.
# در کد زیر آی یک متغییریه که توی اون رنج میتونیم بهش دسترسی داشته باشیم
#for i in range(10,1-1):    # خروجی: آی میاد از ده تا یک یکی یکی میاد عقب.
#    print(i)

#total = 0
#for i in range(5):
#    print(i)
#    print(total)
#    total += i
#print(total)
# یا اینجوری که بهتره.
#total = 0
#for i in range(5):
#    total = total * i
#print(total)
# اگر بخوایم جواب صفر نشه کد رو به شکل زیر می نویسیم.
total = 1
for i in range(1,5):
    total = total * i
print(total)
