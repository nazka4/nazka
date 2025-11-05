from tkinter import *
from PIL import ImageTk, Image

pizza_num = 0
sandwich_num = 0
fries_num = 0
pizza_price = 50
sandwich_price = 100
fries_price = 30
# -------------------------------------------------------
def inc_pizza():
    global pizza_num
    pizza_num += 1
    if pizza_num > 10 :
        pizza_num = 10
    pizza_variable.set(pizza_num)

def dec_pizza():
    global pizza_num
    pizza_num -= 1
    if pizza_num < 0 :
        pizza_num = 0
    pizza_variable.set(pizza_num)
# -------------------------------------------------------
def inc_sandwich():
    global sandwich_num
    sandwich_num += 1
    if sandwich_num > 10 :
        sandwich_num = 10
    sand_variable.set(sandwich_num)

def dec_sandwich():
    global sandwich_num
    sandwich_num -= 1
    if sandwich_num < 0 :
        sandwich_num = 0
    sand_variable.set(sandwich_num)
# -------------------------------------------------------
def inc_fries():
    global fries_num
    fries_num += 1
    if fries_num > 10 :
        fries_num = 10
    potato_variable.set(fries_num)

def dec_fries():
    global fries_num
    fries_num -= 1
    if fries_num < 0 :
        fries_num = 0
    potato_variable.set(fries_num)


def orderfood():
    order = Toplevel()
    order.title("Order")

    food_lbl = Label(order, text= "FOOD NAME: ")
    food_lbl.grid(row = 0 , column = 0)


    price_label = Label(order, text = "PRICE: ")
    price_label.grid(row=0 , column= 1 )

    number_label = Label(order, text = "NUMBER: ")
    number_label.grid(row=0 , column=2 )

    

    price_order_label = Label(order, text = "PRICE: ")
    price_order_label.grid(row=0 , column= 3 )

    row = 1
    if pizza_num > 0:
        pizza = Label(order, text="PIZZA")
        pizza.grid(row=row, column=0)
        price = Label(order, text=f"{pizza_price}")
        price.grid(row=row, column=1)
        number = Label(order, text=f"{pizza_num}")
        number.grid(row=row, column=2)
        finish = Label(order, text=f"{pizza_num * pizza_price}")
        finish.grid(row=row, column=3)
        row += 1

    if sandwich_num > 0:
        sandwich = Label(order, text="SANDWICH")
        sandwich.grid(row=row, column=0)
        price = Label(order, text=f"{sandwich_price}")
        price.grid(row=row, column=1)
        number = Label(order, text=f"{sandwich_num}")
        number.grid(row=row, column=2)
        finish = Label(order, text=f"{sandwich_num * sandwich_price}")
        finish.grid(row=row, column=3)
        row += 1

    if fries_num > 0:
        potato = Label(order, text="FRENCH FRIES")
        potato.grid(row=row, column=0)
        price = Label(order, text=f"{fries_price}")
        price.grid(row=row, column=1)
        number = Label(order, text=f"{fries_num}")
        number.grid(row=row, column=2)
        finish = Label(order, text=f"{fries_num * fries_price}")
        finish.grid(row=row, column=3)
        row += 1


    
root = Tk()

# pizza
image = Image.open("pizza.png")
img = image.resize((200, 100))
myImage = ImageTk.PhotoImage(image=img)

label = Label(root, image=myImage)
label.grid(row=0, column=0, rowspan=3)

pizza_lbl = Label(root, text="pizza", padx=20, font=("", 16))
pizza_lbl.grid(row=0, column=1)

price_lbl = Label(root, text="50$", padx=20, font=("", 16))
price_lbl.grid(row=1, column=1)

inc_btn = Button(root, text="+", width=10, height=2, bg="dark red" , command = inc_pizza)
inc_btn.grid(row=0, column=2)

pizza_variable = IntVar()
pizza_variable.set(0)

number_pizza = Label(root, textvariable= pizza_variable)
number_pizza.grid(row=1, column=2)

dec_btn = Button(root, text="-", width=10, height=2, bg="dark red", command = dec_pizza)
dec_btn.grid(row=2, column=2)

# sandwich
image2 = Image.open("burgur.png")
img2 = image2.resize((200, 100))
myimage2 = ImageTk.PhotoImage(image=img2)

Label2 = Label(root, image=myimage2)
Label2.grid(row=3, column=0, rowspan=3)

sand_lbl = Label(root, text="Sandwich", padx=20, font=("", 16))
sand_lbl.grid(row=3, column=1)

price_lbl = Label(root, text="$100", padx=20, font=("", 16))
price_lbl.grid(row=4, column=1)

inc_btn2 = Button(root, text="+", width=10, height=2, bg="dark red", command = inc_sandwich)
inc_btn2.grid(row=3, column=2)

sand_variable = IntVar()
sand_variable.set(0)

number_sand = Label(root, textvariable=sand_variable)
number_sand.grid(row=4, column=2)

dec_btn2 = Button(root, text="-", width=10, height=2, bg="dark red", command = dec_sandwich)
dec_btn2.grid(row=5, column=2)

# fries
image3 = Image.open("frenchfries.png")
img3 = image3.resize((200, 100))
myimage3 = ImageTk.PhotoImage(image=img3)

Label3 = Label(root, image=myimage3)
Label3.grid(row=6, column=0, rowspan=3)

potato_lbl = Label(root, text="French Fries", padx=20, font=("", 16))
potato_lbl.grid(row=6, column=1)

price_lbl = Label(root, text="$30", padx=20, font=("", 16))
price_lbl.grid(row=7, column=1)

inc_btn3 = Button(root, text="+", width=10, height=2, bg="dark red", command = inc_fries)
inc_btn3.grid(row=6, column=2)

potato_variable = IntVar()
potato_variable.set(0)

number_potato = Label(root, textvariable=potato_variable)
number_potato.grid(row=7, column=2)

dec_btn3 = Button(root, text="-", width=10, height=2, bg="dark red", command = dec_fries)
dec_btn3.grid(row=8, column=2)

btn_order = Button(root, text="Order", bg="light green", command = orderfood)
btn_order.grid(row=9, column=0, sticky=EW)

btn_close = Button(root, text="Cancel", bg="dark red", command = exit)
btn_close.grid(row=9, column=1, columnspan=2, sticky=EW)

root.mainloop()