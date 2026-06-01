from tkinter import *
from tkinter import ttk, messagebox
from db_connect import conn, cursor

root = Tk()
root.title("Student Registration")
root.geometry("700x550")
root.config(bg="#F3F2EF")

# ================= REGISTER FUNCTION =================
def register_student():
    name = name_var.get()
    email = email_var.get()
    dept = dept_var.get()
    cgpa = cgpa_var.get()
    password = pass_var.get()

    if name == "" or email == "" or dept == "" or cgpa == "" or password == "":
        messagebox.showerror("Error", "All Fields Are Required")
        return

    try:
        cursor.execute(
            "INSERT INTO students(name,email,department,cgpa,password) VALUES(%s,%s,%s,%s,%s)",
            (name, email, dept, cgpa, password)
        )

        conn.commit()

        messagebox.showinfo("Success", "Student Registered Successfully")

        name_var.set("")
        email_var.set("")
        dept_combo.current(0)
        cgpa_combo.current(0)
        pass_var.set("")

    except Exception as e:
        messagebox.showerror("Database Error", str(e))

# ================= HEADER =================
Label(
    root,
    text="STUDENT REGISTRATION",
    font=("Arial", 22, "bold"),
    bg="#0077B5",
    fg="white",
    pady=10
).pack(fill=X)

# ================= FORM FRAME =================
frame = Frame(root, bg="white", bd=3, relief=RIDGE)
frame.place(x=150, y=100, width=400, height=350)

# ================= VARIABLES =================
name_var = StringVar()
email_var = StringVar()
dept_var = StringVar()
cgpa_var = StringVar()
pass_var = StringVar()

# ================= NAME =================
Label(
    frame,
    text="Name",
    font=("Arial", 12),
    bg="white"
).grid(row=0, column=0, padx=20, pady=15, sticky=W)

Entry(
    frame,
    textvariable=name_var,
    width=30
).grid(row=0, column=1)

# ================= EMAIL =================
Label(
    frame,
    text="Email",
    font=("Arial", 12),
    bg="white"
).grid(row=1, column=0, padx=20, pady=15, sticky=W)

Entry(
    frame,
    textvariable=email_var,
    width=30
).grid(row=1, column=1)

# ================= DEPARTMENT =================
Label(
    frame,
    text="Department",
    font=("Arial", 12),
    bg="white"
).grid(row=2, column=0, padx=20, pady=15, sticky=W)

dept_combo = ttk.Combobox(
    frame,
    textvariable=dept_var,
    width=27,
    state="readonly"
)

dept_combo["values"] = (
    "Computer Science",
    "Information Technology",
    "Artificial Intelligence & Data Science",
    "Artificial Intelligence & Machine Learning",
    "Electronics & Communication",
    "Electrical & Electronics",
    "Mechanical Engineering",
    "Civil Engineering",
    "MBA"
)

dept_combo.grid(row=2, column=1)
dept_combo.current(0)

# ================= CGPA =================
Label(
    frame,
    text="CGPA",
    font=("Arial", 12),
    bg="white"
).grid(row=3, column=0, padx=20, pady=15, sticky=W)

cgpa_combo = ttk.Combobox(
    frame,
    textvariable=cgpa_var,
    width=27,
    state="readonly"
)

cgpa_combo["values"] = (
    "6.0",
    "6.5",
    "7.0",
    "7.5",
    "8.0",
    "8.5",
    "9.0",
    "9.5",
    "10.0"
)

cgpa_combo.grid(row=3, column=1)
cgpa_combo.current(0)

# ================= PASSWORD =================
Label(
    frame,
    text="Password",
    font=("Arial", 12),
    bg="white"
).grid(row=4, column=0, padx=20, pady=15, sticky=W)

Entry(
    frame,
    textvariable=pass_var,
    show="*",
    width=30
).grid(row=4, column=1)

# ================= REGISTER BUTTON =================
Button(
    frame,
    text="Register",
    font=("Arial", 12, "bold"),
    bg="#0077B5",
    fg="white",
    width=15,
    command=register_student
).grid(row=5, columnspan=2, pady=25)

root.mainloop()