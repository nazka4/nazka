from tkinter import*
from datetime import datetime

counter_list = []
counter = 0

# تابع گرفتن نوبت
def press(op):
    global counter_list
    if counter_list:
        num = counter_list.pop(0)
        if op == "lop1":
            lop1_var.set(num)
        elif op == "lop2":
            lop2_var.set(num)
        elif op == "lop3":
            lop3_var.set(num)
        waiting_var.set(f"Waiting: {len(counter_list)}")

# تابع گرفتن تاریخ و زمان
def get_time():
    return datetime.now().strftime("%H:%M:%S")
def get_date():
    return datetime.now().strftime("%d:%m:%Y")

# تابع گرفتن شماره مشتری
def get_number():
    global counter_list , counter
    counter += 1
    counter_list.append(counter)
    counter_var.set(f"Your Turn is {counter}")
    waiting_var.set(f"Waiting: {len(counter_list)}")
    time_var.set(get_time())
    date_var.set(get_date())
conf = {
    "Turn": {
        "text": "Get a Number!",
        "bg": "#a27ae6",
        "height": 2,
        "padx": 5,
        "font": ("Courier", 13)
    },
    "Cancel": {
        "text": "Cancel",
        "bg": "#a27ae6",
        "height": 2,
        "padx": 5,
        "font": ("Courier", 13)
    },
    "op1": {
        "text": "Operator 1",
        "bg": "#a27ae6",
        "height": 2,
        "padx": 5,
        "font": ("Courier", 13)
    },
    "op2": {
        "text": "Operator 2",
        "bg": "#a27ae6",
        "height": 2,
        "padx": 5,
        "font": ("Courier", 13)
    },
    "op3": {
        "text": "Operator 3",
        "bg": "#a27ae6",
        "height": 2,
        "padx": 5,
        "font": ("Courier", 13)
    }
}

# اول root ساخته میشه
root = Tk()
root.geometry("170x270+420+20")
root.resizable(0, 0)
root.config(bg="#F8EFBA")

# بعدش متغیرهای Tkinter
lop1_var = StringVar(value="---")
lop2_var = StringVar(value="---")
lop3_var = StringVar(value="---")
date_var = StringVar()
time_var = StringVar()
counter_var = StringVar()
waiting_var = StringVar(value="Waiting: 0")

Button(root, cnf=conf["Turn"], command=get_number).grid(row=0, column=0, padx=13, pady=13)
Button(root, cnf=conf["Cancel"], command=root.quit).grid(row=0, column=1, padx=13, pady=13)

# Operator window
operator = Toplevel(root)
operator.geometry("450x190+20+20")
operator.title("Bank Turning")
operator.config(bg="#F8C291")

Button(operator, cnf=conf["op1"], command=lambda: press("lop1")).grid(row=0, column=0, padx=13, pady=13)
Label(operator, textvariable=lop1_var, width=5, height=2, font=("Times", 20, "bold"), bg="#8cba98", borderwidth=3).grid(row=1, column=0)

Button(operator, cnf=conf["op2"], command=lambda: press("lop2")).grid(row=0, column=1, padx=13, pady=13)
Label(operator, textvariable=lop2_var, width=5, height=2, font=("Times", 20, "bold"), bg="#8cba98", borderwidth=3).grid(row=1, column=1)

Button(operator, cnf=conf["op3"], command=lambda: press("lop3")).grid(row=0, column=2, padx=13, pady=13)
Label(operator, textvariable=lop3_var, width=5, height=2, font=("Times", 20, "bold"), bg="#8cba98", borderwidth=3).grid(row=1, column=2)

# Customer window
customer = Toplevel(root)
customer.geometry("250x300+620+20")
customer.resizable(0, 0)
customer.config(bg="#d9fffe")

Label(customer, textvariable=date_var, font=("Courier", 15, "bold"), bg="#d9fffe").grid(row=0, column=0, sticky="nsew")
Label(customer, textvariable=time_var, font=("Courier", 15, "bold"), bg="#d9fffe").grid(row=1, column=0, sticky="nsew")
Label(customer, textvariable=counter_var, font=("Courier", 15, "bold"), bg="#d9fffe").grid(row=2, column=0, sticky="nsew")
Label(customer, textvariable=waiting_var, font=("Courier", 15, "bold"), bg="#d9fffe").grid(row=3, column=0, sticky="nsew")

root.mainloop()