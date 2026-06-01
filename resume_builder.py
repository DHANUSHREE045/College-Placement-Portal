from tkinter import *
from tkinter import messagebox
from db_connect import conn, cursor

root = Tk()
root.title("Resume Builder")
root.geometry("800x600")
root.config(bg="#F3F2EF")

def save_resume():

    email = email_var.get()
    skills = skills_var.get()
    projects = projects_var.get()
    certifications = cert_var.get()

    cursor.execute(
        """
        UPDATE students
        SET skills=%s,
            projects=%s,
            certifications=%s
        WHERE email=%s
        """,
        (skills, projects, certifications, email)
    )

    conn.commit()

    messagebox.showinfo(
        "Success",
        "Resume Details Saved Successfully"
    )

Label(
    root,
    text="RESUME BUILDER",
    font=("Arial",22,"bold"),
    bg="#0077B5",
    fg="white"
).pack(fill=X)

email_var = StringVar()
skills_var = StringVar()
projects_var = StringVar()
cert_var = StringVar()

frame = Frame(root,bg="white")
frame.pack(pady=30)

Label(frame,text="Student Email",bg="white").grid(row=0,column=0,pady=10)
Entry(frame,textvariable=email_var,width=40).grid(row=0,column=1)

Label(frame,text="Skills",bg="white").grid(row=1,column=0,pady=10)
Entry(frame,textvariable=skills_var,width=40).grid(row=1,column=1)

Label(frame,text="Projects",bg="white").grid(row=2,column=0,pady=10)
Entry(frame,textvariable=projects_var,width=40).grid(row=2,column=1)

Label(frame,text="Certifications",bg="white").grid(row=3,column=0,pady=10)
Entry(frame,textvariable=cert_var,width=40).grid(row=3,column=1)

Button(
    frame,
    text="Save Resume",
    bg="#0077B5",
    fg="white",
    font=("Arial",12,"bold"),
    command=save_resume
).grid(row=4,columnspan=2,pady=20)

root.mainloop()