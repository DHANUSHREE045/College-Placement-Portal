from tkinter import *
from tkinter import messagebox
from db_connect import cursor
import os

root = Tk()
root.title("Student Login")
root.geometry("600x400")
root.config(bg="#F3F2EF")

# ================= LOGIN FUNCTION =================
def login_student():
    email = email_var.get()
    password = pass_var.get()

    if email == "" or password == "":
        messagebox.showerror("Error", "All Fields Are Required")
        return

    cursor.execute(
        "SELECT * FROM students WHERE email=%s AND password=%s",
        (email, password)
    )

    row = cursor.fetchone()

    if row:
        messagebox.showinfo("Success", "Login Successful")
        root.destroy()
        os.system("python student_dashboard.py")
    else:
        messagebox.showerror("Error", "Invalid Email or Password")

# ================= HEADER =================
Label(
    root,
    text="STUDENT LOGIN",
    font=("Arial", 22, "bold"),
    bg="#0077B5",
    fg="white",
    pady=10
).pack(fill=X)

frame = Frame(root, bg="white", bd=3, relief=RIDGE)
frame.place(x=120, y=100, width=350, height=200)

email_var = StringVar()
pass_var = StringVar()

# ================= EMAIL =================
Label(
    frame,
    text="Email",
    font=("Arial", 12),
    bg="white"
).grid(row=0, column=0, padx=20, pady=20)

Entry(
    frame,
    textvariable=email_var,
    width=25
).grid(row=0, column=1)

# ================= PASSWORD =================
Label(
    frame,
    text="Password",
    font=("Arial", 12),
    bg="white"
).grid(row=1, column=0, padx=20, pady=20)

Entry(
    frame,
    textvariable=pass_var,
    show="*",
    width=25
).grid(row=1, column=1)

# ================= LOGIN BUTTON =================
Button(
    frame,
    text="Login",
    font=("Arial", 12, "bold"),
    bg="#0077B5",
    fg="white",
    width=15,
    command=login_student
).grid(row=2, columnspan=2, pady=20)

root.mainloop()