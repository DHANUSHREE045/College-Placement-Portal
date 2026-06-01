from tkinter import *
from tkinter import messagebox
import os

root = Tk()
root.title("College Placement Portal")
root.geometry("1540x800+0+0")
root.config(bg="#F3F2EF")

# ================= HEADER =================
header = Label(
    root,
    text="COLLEGE PLACEMENT PORTAL",
    font=("Arial", 28, "bold"),
    bg="#0077B5",
    fg="white",
    pady=15
)
header.pack(fill=X)

# ================= TITLE =================
title = Label(
    root,
    text="Welcome to Placement Management System",
    font=("Arial", 20, "bold"),
    bg="#F3F2EF",
    fg="#0077B5"
)
title.pack(pady=30)

# ================= MAIN FRAME =================
main_frame = Frame(root, bg="#F3F2EF")
main_frame.pack(pady=30)

# ================= FUNCTIONS =================

def open_student():
    os.system("python student_login.py")

def open_company():
    os.system("python company_login.py")

def open_admin():
    os.system("python admin_login.py")

# ================= STUDENT CARD =================
student_frame = Frame(
    main_frame,
    bg="white",
    bd=3,
    relief=RIDGE,
    width=300,
    height=250
)
student_frame.grid(row=0, column=0, padx=30)

Label(
    student_frame,
    text="STUDENT",
    font=("Arial", 18, "bold"),
    bg="white",
    fg="#0077B5"
).pack(pady=20)

Label(
    student_frame,
    text="Register & Apply\nfor Jobs",
    font=("Arial", 12),
    bg="white"
).pack(pady=10)

Button(
    student_frame,
    text="Student Login",
    font=("Arial", 12, "bold"),
    bg="#0077B5",
    fg="white",
    width=18,
    command=open_student
).pack(pady=20)

# ================= COMPANY CARD =================
company_frame = Frame(
    main_frame,
    bg="white",
    bd=3,
    relief=RIDGE,
    width=300,
    height=250
)
company_frame.grid(row=0, column=1, padx=30)

Label(
    company_frame,
    text="COMPANY",
    font=("Arial", 18, "bold"),
    bg="white",
    fg="#0077B5"
).pack(pady=20)

Label(
    company_frame,
    text="Post Jobs &\nView Applicants",
    font=("Arial", 12),
    bg="white"
).pack(pady=10)

Button(
    company_frame,
    text="Company Login",
    font=("Arial", 12, "bold"),
    bg="#0077B5",
    fg="white",
    width=18,
    command=open_company
).pack(pady=20)

# ================= ADMIN CARD =================
admin_frame = Frame(
    main_frame,
    bg="white",
    bd=3,
    relief=RIDGE,
    width=300,
    height=250
)
admin_frame.grid(row=0, column=2, padx=30)

Label(
    admin_frame,
    text="ADMIN",
    font=("Arial", 18, "bold"),
    bg="white",
    fg="#0077B5"
).pack(pady=20)

Label(
    admin_frame,
    text="Manage Students,\nCompanies & Jobs",
    font=("Arial", 12),
    bg="white"
).pack(pady=10)

Button(
    admin_frame,
    text="Admin Login",
    font=("Arial", 12, "bold"),
    bg="#0077B5",
    fg="white",
    width=18,
    command=open_admin
).pack(pady=20)

# ================= EXIT BUTTON =================
Button(
    root,
    text="Exit",
    font=("Arial", 12, "bold"),
    bg="red",
    fg="white",
    width=15,
    command=root.destroy
).pack(pady=30)

root.mainloop()