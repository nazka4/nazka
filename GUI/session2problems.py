from tkinter import *
screen = Tk()
screen.geometry("300x300")
screen.config(bg="purple")

# درست کردن کامپوننت ها
lbll(screen,text="USERNAME",bg="purple",fg="white",font=("impact",20)).pack
lbll.grid()
ent1 = Entry(screen)
ent1.pack()

Label(screen,text="PASSWORD",bg="purple",fg="white",font=("impact",20)).pack
ent1 = Entry(screen)
ent1.pack()

screen.mainloop()