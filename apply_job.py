from tkinter import *
from tkinter import ttk, messagebox
from db_connect import conn, cursor

root = Tk()
root.title("Apply Job")
root.geometry("900x500")
root.config(bg="#F3F2EF")

def apply_job():
    selected = job_table.focus()

    if selected == "":
        messagebox.showerror("Error", "Select a Job First")
        return

    values = job_table.item(selected, "values")

    company = values[0]
    job_title = values[1]

    student_name = student_var.get()

    if student_name == "":
        messagebox.showerror("Error", "Enter Student Name")
        return

    cursor.execute(
        "INSERT INTO applications(student_name, company_name, job_title, status) VALUES(%s,%s,%s,%s)",
        (student_name, company, job_title, "Applied")
    )

    conn.commit()

    messagebox.showinfo("Success", "Job Applied Successfully")

# ================= HEADER =================
Label(
    root,
    text="APPLY FOR JOB",
    font=("Arial",22,"bold"),
    bg="#0077B5",
    fg="white"
).pack(fill=X)

# Student Name
frame = Frame(root, bg="#F3F2EF")
frame.pack(pady=10)

Label(frame, text="Student Name", bg="#F3F2EF").grid(row=0,column=0,padx=10)

student_var = StringVar()

Entry(frame, textvariable=student_var, width=30).grid(row=0,column=1)

# ================= JOB TABLE =================
table_frame = Frame(root)
table_frame.pack(fill=BOTH, expand=True, padx=20, pady=20)

job_table = ttk.Treeview(
    table_frame,
    columns=("Company","Job Title","Package","CGPA")
)

job_table.heading("Company", text="Company")
job_table.heading("Job Title", text="Job Title")
job_table.heading("Package", text="Package")
job_table.heading("CGPA", text="CGPA")

job_table["show"] = "headings"

job_table.pack(fill=BOTH, expand=True)

cursor.execute(
    "SELECT company_name, job_title, package, cgpa_required FROM jobs"
)

rows = cursor.fetchall()

for row in rows:
    job_table.insert("", END, values=row)

Button(
    root,
    text="Apply Selected Job",
    font=("Arial",12,"bold"),
    bg="#0077B5",
    fg="white",
    command=apply_job
).pack(pady=10)

root.mainloop()