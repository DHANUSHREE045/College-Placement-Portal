from tkinter import *
from db_connect import cursor
import os
root = Tk()
root.title("Admin Dashboard")
root.geometry("1000x600")
root.config(bg="#F3F2EF")

Label(
    root,
    text="ADMIN DASHBOARD",
    font=("Arial",24,"bold"),
    bg="#0077B5",
    fg="white"
).pack(fill=X)

cursor.execute("SELECT COUNT(*) FROM students")
students = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM companies")
companies = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM jobs")
jobs = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM applications")
applications = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM applications WHERE status='Shortlisted'")
shortlisted = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM applications WHERE status='Selected'")
selected = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM applications WHERE status='Rejected'")
rejected = cursor.fetchone()[0]

frame = Frame(root,bg="#F3F2EF")
frame.pack(pady=50)

Label(
    frame,
    text=f"Total Students : {students}",
    font=("Arial",18,"bold"),
    bg="#F3F2EF"
).pack(pady=10)

Label(
    frame,
    text=f"Total Companies : {companies}",
    font=("Arial",18,"bold"),
    bg="#F3F2EF"
).pack(pady=10)

Label(
    frame,
    text=f"Total Jobs : {jobs}",
    font=("Arial",18,"bold"),
    bg="#F3F2EF"
).pack(pady=10)

Label(
    frame,
    text=f"Total Applications : {applications}",
    font=("Arial",18,"bold"),
    bg="#F3F2EF"
).pack(pady=10)

Button(
    frame,
    text="Placement Statistics",
    bg="#0077B5",
    fg="white",
    font=("Arial",12,"bold"),
    command=lambda: os.system("python placement_stats.py")
).pack(pady=20)

root.mainloop()