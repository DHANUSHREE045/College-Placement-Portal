from tkinter import *
from tkinter import ttk
import os
from db_connect import cursor

root = Tk()
root.title("Student Dashboard")
root.geometry("1200x700")
root.config(bg="#F3F2EF")

# ================= FETCH JOBS =================
def fetch_jobs():
    cursor.execute(
        "SELECT company_name, job_title, package, cgpa_required FROM jobs"
    )

    rows = cursor.fetchall()

    job_table.delete(*job_table.get_children())

    for row in rows:
        job_table.insert("", END, values=row)

# ================= HEADER =================
Label(
    root,
    text="STUDENT DASHBOARD",
    font=("Arial", 24, "bold"),
    bg="#0077B5",
    fg="white",
    pady=10
).pack(fill=X)

# ================= BUTTON FRAME =================
btn_frame = Frame(root, bg="#F3F2EF")
btn_frame.pack(pady=20)

Button(
    btn_frame,
    text="Refresh Jobs",
    font=("Arial", 12, "bold"),
    bg="#0077B5",
    fg="white",
    width=20,
    command=fetch_jobs
).grid(row=0, column=0, padx=10)

Button(
    btn_frame,
    text="Apply Job",
    font=("Arial", 12, "bold"),
    bg="#0077B5",
    fg="white",
    width=20,
    command=lambda: os.system("python apply_job.py")
).grid(row=0, column=1, padx=10)

Button(
    btn_frame,
    text="My Applications",
    font=("Arial",12,"bold"),
    bg="#0077B5",
    fg="white",
    width=20,
    command=lambda: os.system("python my_applications.py")
).grid(row=0,column=2,padx=10)

Button(
    btn_frame,
    text="Logout",
    font=("Arial", 12, "bold"),
    bg="red",
    fg="white",
    width=20,
    command=root.destroy
).grid(row=0, column=3, padx=10)

Button(
    btn_frame,
    text="Resume Builder",
    font=("Arial",12,"bold"),
    bg="#0077B5",
    fg="white",
    width=20,
    command=lambda: os.system("python resume_builder.py")
).grid(row=0,column=3,padx=10)
# ================= TABLE FRAME =================
table_frame = Frame(root)
table_frame.pack(pady=20, fill=BOTH, expand=True)

scroll_x = Scrollbar(table_frame, orient=HORIZONTAL)
scroll_y = Scrollbar(table_frame, orient=VERTICAL)

job_table = ttk.Treeview(
    table_frame,
    columns=("Company", "Job Title", "Package", "CGPA"),
    xscrollcommand=scroll_x.set,
    yscrollcommand=scroll_y.set
)

scroll_x.pack(side=BOTTOM, fill=X)
scroll_y.pack(side=RIGHT, fill=Y)

scroll_x.config(command=job_table.xview)
scroll_y.config(command=job_table.yview)

job_table.heading("Company", text="Company Name")
job_table.heading("Job Title", text="Job Title")
job_table.heading("Package", text="Package")
job_table.heading("CGPA", text="Required CGPA")

job_table["show"] = "headings"

job_table.column("Company", width=250)
job_table.column("Job Title", width=250)
job_table.column("Package", width=150)
job_table.column("CGPA", width=150)

job_table.pack(fill=BOTH, expand=True)

# ================= LOAD JOBS =================
fetch_jobs()

root.mainloop()