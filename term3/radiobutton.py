from tkinter import*

def check():
    selector = var.get()
    print(f"selected Item is : {selector}")
    if selector == "BLUE":
        screen.config(bg="Blue")
        R1.config(bg="Blue")
        R2.config(bg="Blue")
        R3.config(bg="Blue")
    elif selector == "RED":
        screen.config(bg="RED")
        R1.config(bg="RED")
        R2.config(bg="RED")
        R3.config(bg="RED")
screen = Tk()
screen.geometry("300x300")
screen.title("Radio Button")
screen.config(bg="#1fb7c4")
screen.resizable(False,False)

var = StringVar(screen,"RED")

R3 = Radiobutton(screen,text="RED",value="RED",bg="#1fb7c4",font=("impact",15),variable=var)
R2 = Radiobutton(screen,text="BLUE",value="BLUE",bg="#1fb7c4",font=("impact",15),variable=var)
R1 = Radiobutton(screen,text="GREEN",value="GREEN",bg="#1fb7c4",font=("impact",15),variable=var)
BTN = Button(screen,bg="yellow",text="PRESS",font=("impact",15),command=check)
R1.grid(row=1 , column=1,padx=10)
R2.grid(row=1 , column=2,padx=10)
R3.grid(row=1 , column=3,padx=10)
BTN.grid(row=2,column=2,pady=15)
screen.mainloop()