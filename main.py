from tkinter import *
from unicodedata import name

root=Tk()
root.title("Login App")
root.geometry("400x500")

frame=Frame(master=root, height=200, width=360, bg="#eac9fc")

lbl1 = Label(frame, text="Full Name", bg="#DCA4FF", fg='white', width=12)
lbl2 = Label(frame, text="Email", bg="#DCA4FF", fg='white', width=12)
lbl3 = Label(frame, text="Enter Password", bg="#DCA4FF", fg='white', width=12)
name_entry = Entry(frame)
email_entry = Entry(frame)
pass_entry = Entry(frame, show="**")
def display():
    name = name_entry.get()
    greet = "\n\nHey, there !"+name
    message = "\nCongratulations for your new account!"
    textbox.insert(END, greet)
    textbox.insert(END, message)
textbox = Text(bg="#E1A0F7", fg="black")
btn = Button(text="Create Account", command=display, bg="red")

x=20
y=20

frame.place(x=20,y=0)
lbl1. place(x=x-20, y=y-20)
name_entry.place(x=150, y=20)
lbl2.place(x=20, y=80)
email_entry.place(x=150, y=80)
lbl3.place(x=20, y=140)
pass_entry.place(x=150, y=140)
btn.place(x=130, y=210)
textbox.place(y=250)
root.mainloop()