#from turtle import*
#def square():
#    for i in range(4):
#        forward(50)
#        right(90)
#square() #تا تابع رو صدا نزنیم اجرا نمیشه.
#penup()
#forward(75)
#pendown()
#square()
#penup()
#forward(75)
#pendown()
#square()
#done()
# یا:
#from turtle import*
#def square(size):
#    for i in range(4):
#        forward(size)
#        right(90)
#square(50)
#penup()
#forward(75)
#pendown()
#square(30)
#penup()
#forward(50)
#pendown()
#square(20)
#done()
# برای منجسم کردن کد به شکل زیر کد رو مینویسیم.
from turtle import*
def square(size):
    for i in range(4):
        forward(size)
        right(90)
    penup()
    forward(size*1.5)
    pendown()
square(100)
square(50)
square(25)
done()