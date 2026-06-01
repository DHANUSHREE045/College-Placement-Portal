from tkinter import *
from tkinter import messagebox
import os

root = Tk()
root.title("Admin Login")
root.geometry("500x350")
root.config(bg="#F3F2EF")

def login():
    if user_var.get()=="admin" and pass_var.get()=="admin123":
        root.destroy()
        os.system("python admin_dashboard.py")
    else:
        messagebox.showerror("Error","Invalid Credentials")

Label(
    root,
    text="ADMIN LOGIN",
    font=("Arial",22,"bold"),
    bg="#0077B5",
    fg="white"
).pack(fill=X)

user_var = StringVar()
pass_var = StringVar()

frame = Frame(root,bg="white")
frame.pack(pady=50)

Label(frame,text="Username",bg="white").grid(row=0,column=0,pady=10)
Entry(frame,textvariable=user_var).grid(row=0,column=1)

Label(frame,text="Password",bg="white").grid(row=1,column=0,pady=10)
Entry(frame,textvariable=pass_var,show="*").grid(row=1,column=1)

Button(
    frame,
    text="Login",
    bg="#0077B5",
    fg="white",
    command=login
).grid(row=2,columnspan=2,pady=20)

root.mainloop()