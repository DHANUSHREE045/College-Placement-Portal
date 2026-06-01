from tkinter import *
from tkinter import messagebox
from db_connect import cursor
import os

root = Tk()
root.title("Company Login")
root.geometry("600x400")
root.config(bg="#F3F2EF")

def login_company():
    email = email_var.get()
    password = pass_var.get()

    if email == "" or password == "":
        messagebox.showerror("Error", "All Fields Required")
        return

    cursor.execute(
        "SELECT * FROM companies WHERE email=%s AND password=%s",
        (email, password)
    )

    row = cursor.fetchone()

    if row:
        messagebox.showinfo("Success", "Login Successful")
        root.destroy()
        os.system("python company_dashboard.py")
    else:
        messagebox.showerror("Error", "Invalid Email or Password")

# Header
Label(
    root,
    text="COMPANY LOGIN",
    font=("Arial",22,"bold"),
    bg="#0077B5",
    fg="white",
    pady=10
).pack(fill=X)

frame = Frame(root,bg="white",bd=3,relief=RIDGE)
frame.place(x=120,y=100,width=350,height=200)

email_var = StringVar()
pass_var = StringVar()

Label(frame,text="Email",bg="white").grid(row=0,column=0,padx=20,pady=20)
Entry(frame,textvariable=email_var,width=25).grid(row=0,column=1)

Label(frame,text="Password",bg="white").grid(row=1,column=0,padx=20,pady=20)
Entry(frame,textvariable=pass_var,show="*",width=25).grid(row=1,column=1)

Button(
    frame,
    text="Login",
    bg="#0077B5",
    fg="white",
    font=("Arial",12,"bold"),
    command=login_company
).grid(row=2,columnspan=2,pady=20)

root.mainloop()