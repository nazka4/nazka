from tkinter import*
from tkinter.ttk import combobox

cars = [
    "MERCEDES-BENZ",
    "FERARRI",
    "LAND ROVER",
    "TOYOTA",
    "NISSAN",
    "BMW"
]

screen = Tk()
screen.geometry("300x300")
screen.title("Radio Button")
screen.config(bg="#1fb7c4")
screen.resizable(False,False)

combo1 = combobox(screen,values=cars,textvariable="")
combo1.current(3)
combo1.pack()

combo1.bind("<<SELECTED-ITEM>>",combo)
screen.mainloop()