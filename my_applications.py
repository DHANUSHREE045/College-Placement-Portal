from tkinter import *
from tkinter import ttk
from db_connect import cursor

root = Tk()
root.title("My Applications")
root.geometry("1000x500")
root.config(bg="#F3F2EF")

Label(
    root,
    text="MY APPLICATIONS",
    font=("Arial",22,"bold"),
    bg="#0077B5",
    fg="white"
).pack(fill=X)

table = ttk.Treeview(
    root,
    columns=("Student","Company","Job","Status","Date")
)

table.heading("Student", text="Student Name")
table.heading("Company", text="Company")
table.heading("Job", text="Job Title")
table.heading("Status", text="Status")
table.heading("Date", text="Applied Date")

table["show"] = "headings"

table.pack(fill=BOTH, expand=True, padx=20, pady=20)

cursor.execute("""
SELECT student_name,
       company_name,
       job_title,
       status,
       applied_date
FROM applications
""")

rows = cursor.fetchall()

for row in rows:
    table.insert("", END, values=row)

root.mainloop()