#open("data.txt","a")
# سه تا روش یا مُد برای بازکردن فایل داریم:
# a: اَی به معنای اَپِند است و یعنی یه چیزی رو به فایل اضافه کنی.
#open("data.txt","r")
# r: به معنای ریید(خواندن)است می تونیم محتویاتش رو بخونیم و بهش دسترسی داشته باشیم.
# مثال:
#f = open("data.txt","r")
#print(f)
# کد بالا خطا میده چون نمیدونه دقیقا چی رو پرینت کنه باید براش  دقیق بگیم ما چی میخوایم.
#method readline:
#f = open("data.txt","r")
#file = f.readline()
#print(file)
#method readlines:
# پرینت کردن همه ی اطلاعات.
#f = open("data.txt","r")
#file = f.readlines()
#print(file)
# از حلقه توی همین متود استفاده میکنیم.
f = open("data.txt","r")
file = f.readlines()
for i in file:
    print(i)
f.close()