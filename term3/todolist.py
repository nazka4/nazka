from tkinter import *

screen = Tk()
screen.geometry("600x400")

#ویجت ها
joblbl = Label(screen , text="Job",font=("",12))
joblbl.place(x=0,y=20)

jobEntry = Entry(screen)
jobEntry.pack(x=40,y=20)

# Todo
todo_lbl = Label(screen,text="Todo",font=("",12),bg="brawn",width=20)
todo_lbl.place(x=0,y=50)
# Doing
doing_lbl = Label(screen,text="Doing",font=("",12),bg="khaki",width=20)
doing_lbl.place(x=200,y=50)
# Done
done_lbl = Label(screen,text="Done",font=("",12),bg="light green",width=20)
done_lbl.place(x=400,y=50)

#todo frame
todo_frame = Frame(screen)
todo_frame.place(x=0,y=100)

todo_listbox = Listbox()




screen.mainloop()