from tkinter import*
screen = Tk()
screen.geometry("600x600")

lbl1 = Label(screen,height=10,width=10,bg="red",text="1")
lbl2 = Label(screen,height=10,width=10,bg="blue",text="2")
lbl3 = Label(screen,height=10,width=10,bg="green",text="3")
lbl4 = Label(screen,height=10,width=10,bg="brown",text="4")
lbl5 = Label(screen,height=10,width=10,bg="pink",text="5")
lbl6 = Label(screen,height=10,width=10,bg="black",text="6")

lbl1.grid(row=1 , column=1)