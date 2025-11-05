from threading import Thread
from tkinter import *
from time import sleep
from tkinter import messagebox

# --------------------------
# ساخت کامند ها (تابع ها)
# --------------------------
def timer1():
    timer1 = int(ent_1.get())
    for reverse in range( timer1 , -1 , -1 ):
        t1_var.set(reverse)
        sleep(1)
        root.update()
    messagebox.showerror( "ALERT1" , "TIME'S UP" )

def thread1():
    TH1 = Thread( target = timer1)
    TH1.start

def timer2():
    timer2 = int(ent_2.get())
    for reverse in range( timer2 , -1 , -1 ):
        t1_var.set(reverse)
        sleep(1)
        root.update()
    messagebox.showerror( "ALERT2" , "TIME'S UP" )

def thread2():
    TH2 = Thread( target = timer2 )
    TH2.start

# --------------------------
# تنظیم پنجره اصلی
# --------------------------
root = Tk()
root.title("Alarm App")
root.geometry("268x250")
root.config(bg="#e3e887")

# --------------------------
# متغیرها
# --------------------------
t1_var = IntVar()
t1_var.set(0)
t2_var = IntVar()
t2_var.set(0)

# --------------------------
# لیبل‌ها
# --------------------------
lbl_1 = Label(root, textvariable=t1_var, bg="#e3e887", width=10, height=3, font=("impact", 16))
lbl_1.grid(row=0, column=0)

lbl_2 = Label(root, textvariable=t2_var, bg="#e3e887", width=10, height=3, font=("impact", 16))
lbl_2.grid(row=0, column=1)

# --------------------------
# ورودی‌ها
# --------------------------
ent_1 = Entry(root)
ent_1.grid(row=1, column=0, padx=5, pady=5)

ent_2 = Entry(root)
ent_2.grid(row=1, column=1, padx=5, pady=5)

# --------------------------
# دکمه‌ها
# --------------------------
btn_1 = Button(root, text="START", bg="#bbffad", fg="green"  , font=("impact"))
btn_1.grid(row=2, column=0, sticky=EW, padx=5, pady=5)

btn_2 = Button(root, text="START", bg="#bbffad", fg="green" , font=("impact"))
btn_2.grid(row=2, column=1, sticky=EW, padx=5, pady=5)

btn_cancel = Button(root, text="Cancel", bg="#f28f8f", fg="white", command=root.destroy , font=("impact"))
btn_cancel.grid(row=3, column=0, columnspan=2, sticky=EW, padx=5, pady=5)

# --------------------------
# اجرای برنامه
# --------------------------
root.mainloop()