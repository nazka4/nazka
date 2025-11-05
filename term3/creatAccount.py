from tkinter import *
from tkinter.ttk import Combobox
from validator_collection import validators,errors

def save():
    name = ent_name.get()
    lastname = ent_lastname.get()
    age = ent_age.get()
    Email = ent_email.get()
    gender = ent_gender.get()
    username = ent_username.get()
    password = ent_password.get()
    repassword = ent_repassword.get()

    if username != "" and password != "" and repassword != "":
        if password == repassword :
            try :
                valid_email = validators.email(Email)
            except(errors.EmptyValueError , errors.InvalidEmailError):
                print("invalid Email Address")
            else:
                print("valid Email Address")

    if password == repassword and len(password) >= 8 and password.capitalize():
        file = open("userdata.txt" , "w") #write
        file.write(f"Name = {name}\n")
        file.write(f"LastName = {lastname}\n")
        file.write(f"Age = {age}\n")
        file.write(f"Email = {valid_email}\n")
        file.write(f"Gender = {gender}\n")
        file.write(f"Username = {username}\n")
        file.write(f"Password = {repassword}")
    else:
        print("Invalid password")


# ساخت صفحه
screen = Tk()
screen.title("Sign-Up")
screen.geometry("500x600")
screen.config(bg="#6b99e3")

# ویجت ها
lbl_name = Label(screen,text="NAME",font=("impact",15),bg="#6b99e3")
lbl_lastname = Label(screen,text="LASTNAME",font=("impact",15),bg="#6b99e3")
lbl_age = Label(screen,text="AGE",font=("impact",15),bg="#6b99e3")
lbl_email = Label(screen,text="EMAIL",font=("impact",15),bg="#6b99e3")
lbl_gender = Label(screen,text="GENDER",font=("impact",15),bg="#6b99e3")
lbl_username = Label(screen,text="USERNAME",font=("impact",15),bg="#6b99e3")
lbl_password = Label(screen,text="PASSWORD",font=("impact",15),bg="#6b99e3")
lbl_repassword = Label(screen,text="CONFIRM YOUR PASSWORD",font=("impact",15),bg="#6b99e3")

ent_name = Entry(screen,font=("impact",15),bg="#6b99e3")
ent_lastname = Entry(screen,font=("impact",15),bg="#6b99e3")
ent_age = Spinbox(screen,from_=0 ,to=100 ,font=("impact",15),bg="#6b99e3")
ent_email = Entry(screen,font=("impact",15),bg="#6b99e3")
ent_gender = Combobox(screen,values=("Male","Female") ,font=("impact",15))
ent_username = Entry(screen,font=("impact",15),bg="#6b99e3")
ent_password = Entry(screen,font=("impact",15),bg="#6b99e3")
ent_repassword = Entry(screen,font=("impact",15),bg="#6b99e3")

save_btn = Button(screen,text="PRESS TO SAVE",font=("impact",10),bg="#6ad970",command=save)
exit_btn = Button(screen,text="PRESS TO EXIT",font=("impact",10),bg="#ed5f5f" , command= exit)

# گرید بندی
lbl_name.grid(row=0 , column=0 , padx=10 , pady=10)
lbl_lastname.grid(row=1 , column=0 , padx=10 , pady=10)
lbl_age.grid(row=2 , column=0 , padx=10 , pady=10)
lbl_email.grid(row=3 , column=0 , padx=10 , pady=10)
lbl_gender.grid(row=4 , column=0 , padx=10 , pady=10)
lbl_username.grid(row=5 , column=0 , padx=10 , pady=10)
lbl_password.grid(row=6 , column=0 , padx=10 , pady=10)
lbl_repassword.grid(row=7 , column=0 , padx=10 , pady=10)

ent_name.grid(row=0 , column=1 , padx=10 , pady=10)
ent_lastname.grid(row=1 , column=1 , padx=10 , pady=10)
ent_age.grid(row=2 , column=1 , padx=10 , pady=10)
ent_email.grid(row=3 , column=1 , padx=10 , pady=10)
ent_gender.grid(row=4 , column=1 , padx=10 , pady=10)
ent_username.grid(row=5 , column=1 , padx=10 , pady=10)
ent_password.grid(row=6 , column=1 , padx=10 , pady=10)
ent_repassword.grid(row=7 , column=1 , padx=10 , pady=10)

save_btn.grid(row=8 , column=1 , padx=10 , pady=10)
exit_btn.grid(row=9 , column=1 , padx=10 , pady=10)

screen.mainloop()