from tkinter import *
from tkinter import messagebox
from db_connect import conn, cursor

root = Tk()
root.title("Post Job")
root.geometry("700x500")
root.config(bg="#F3F2EF")

def save_job():

    company = company_var.get()
    title = title_var.get()
    package = package_var.get()
    cgpa = cgpa_var.get()

    if company == "" or title == "" or package == "" or cgpa == "":
        messagebox.showerror("Error","All Fields Required")
        return

    cursor.execute(
        "INSERT INTO jobs(company_name,job_title,package,cgpa_required) VALUES(%s,%s,%s,%s)",
        (company,title,package,cgpa)
    )

    conn.commit()

    messagebox.showinfo("Success","Job Posted Successfully")

    company_var.set("")
    title_var.set("")
    package_var.set("")
    cgpa_var.set("")

Label(
    root,
    text="POST JOB",
    font=("Arial",22,"bold"),
    bg="#0077B5",
    fg="white"
).pack(fill=X)

frame = Frame(root,bg="white",bd=3,relief=RIDGE)
frame.pack(pady=50)

company_var = StringVar()
title_var = StringVar()
package_var = StringVar()
cgpa_var = StringVar()

Label(frame,text="Company Name",bg="white").grid(row=0,column=0,padx=20,pady=15)
Entry(frame,textvariable=company_var,width=30).grid(row=0,column=1)

Label(frame,text="Job Title",bg="white").grid(row=1,column=0,padx=20,pady=15)
Entry(frame,textvariable=title_var,width=30).grid(row=1,column=1)

Label(frame,text="Package (LPA)",bg="white").grid(row=2,column=0,padx=20,pady=15)
Entry(frame,textvariable=package_var,width=30).grid(row=2,column=1)

Label(frame,text="Required CGPA",bg="white").grid(row=3,column=0,padx=20,pady=15)
Entry(frame,textvariable=cgpa_var,width=30).grid(row=3,column=1)

Button(
    frame,
    text="Post Job",
    bg="#0077B5",
    fg="white",
    font=("Arial",12,"bold"),
    command=save_job
).grid(row=4,columnspan=2,pady=20)

root.mainloop()