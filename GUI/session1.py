# وارد کردن کتابخانه
from  tkinter import*

# ساختن یک صفحه
screen = Tk()
# تنظیمات صفحه
screen.config(bg="#74a3ed")
# تنظیمات سایز و اندازه و تصویر
screen.geometry("500x500")
# تابع دستور:
def order():
    if ent.get() == "red":
        screen.config(bg="red")
    elif ent.get() == "green":
        screen.config(bg="green")
    elif ent.get() == "blue":
        screen.config(bg="blue")
    elif ent.get() == "yellow":
        screen.config(bg="yellow")
    elif ent.get() == "pink":
        screen.config(bg="pink")
lbl = Label(screen,text="what color do you want to apply",
            bg="#74a3ed",
            font=("impact",20)).pack()
ent = Entry(screen)
ent.pack()
btn = Button(screen,
             text="press to continue",
             bg="red",fg="white",
             font=("impact",20),
             command=order).pack()
screen.mainloop()