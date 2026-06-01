from tkinter import *
import os
import os

root = Tk()
root.title("Company Dashboard")
root.geometry("1200x700")
root.config(bg="#F3F2EF")

Label(
    root,
    text="COMPANY DASHBOARD",
    font=("Arial",24,"bold"),
    bg="#0077B5",
    fg="white"
).pack(fill=X)

btn_frame = Frame(root,bg="#F3F2EF")
btn_frame.pack(pady=30)

Button(
    btn_frame,
    text="Post Job",
    width=20,
    font=("Arial",12,"bold"),
    bg="#0077B5",
    fg="white",
    command=lambda: os.system("python post_job.py")
).grid(row=0,column=0,padx=20)

Button(
    btn_frame,
    text="View Applicants",
    width=20,
    font=("Arial",12,"bold"),
    bg="#0077B5",
    fg="white",
    command=lambda: os.system("python view_applicants.py")
).grid(row=0,column=1,padx=20)
Button(
    btn_frame,
    text="Logout",
    width=20,
    font=("Arial",12,"bold"),
    bg="red",
    fg="white",
    command=root.destroy
).grid(row=0,column=2,padx=20)

root.mainloop()