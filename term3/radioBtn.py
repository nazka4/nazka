from tkinter import *

root = Tk()
root.title("Radio Button")
root.geometry("200x150")
root.config(bg="pink")

v = StringVar(root,"1")

rb_1 = Radiobutton(root,text="Radio Button 1",variable=v,value="1",bg="pink",pady=10)
rb_2 = Radiobutton(root,text="Radio Button 2",variable=v,value="2",bg="pink",pady=10)
rb_3 = Radiobutton(root,text="Radio Button 3",variable=v,value="3",bg="pink",pady=10)
rb_4 = Radiobutton(root,text="Radio Button 4",variable=v,value="4",bg="pink",pady=10)



rb_1.pack()
rb_2.pack()
rb_3.pack()
rb_4.pack()


root.mainloop()