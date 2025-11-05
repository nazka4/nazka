from tkinter import *
from tkinter.ttk import Combobox
from datetime import datetime

# تابع اجرا
def run():
    day = day_combo.get()
    subject = job_ent.get()
    start = startbox.get()
    end = endbox.get()

if day != "" and subject != "" and start != "" and end != "":
    now = datetime.now()
    dd = now.day
    mm = now.month 
    yy = now.year
# ساخت صفحه
screen = Tk()
screen.geometry("600x400")
screen.config(bg="light green")

# ویجت ها
job_lbl = Label(screen, text="JOB:",font=("impact",20),bg="light green")
job_ent = Entry(screen,bg="light green",font=("impact",20))

day_lbl = Label(screen, text="DAY:",font=("impact",20),bg="light green")
day_combo = Combobox(screen,values=("Saturday",
"Sunday",
"Monday",
"Tuesday",
"Wednesday",
"Thursday",
"Friday"),background="light green")

desc_lbl = Label(screen, text="DESCRIPTION:",font=("impact",20),bg="light green")
desc_ent = Entry(screen,bg="light green",font=("impact",20))

time_lbl = Label(screen, text="TIME:",font=("impact",20),bg="light green")
startbox = Spinbox(screen,bg="light green",from_= 1 , to = 24)
endbox = Spinbox(screen,bg="light green",from_= 0 , to = 60)

save_btn = Button(screen,text="SAVE",font=("impact",12),bg="green",fg="white")
err_lbl = Label(screen, text="",bg="light green")

# لایه بندی
job_lbl.place(x=20 , y=30)
job_ent.place(x=150 , y=40)

day_lbl.place(x = 20 , y = 100)
day_combo.place(x = 150 , y = 110)

desc_lbl.place(x=20 , y=180)
desc_ent.place(x=190 , y=190)

time_lbl.place(x=20 , y=260)
startbox.place(x=150 , y=260)
endbox.place(x=350 , y=260)

save_btn.place(x=20 , y=340)
err_lbl.place(x=20 , y=380)

# اجرا صفحه
screen.mainloop()