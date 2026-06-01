from tkinter import *
from tkinter import messagebox
from db_connect import conn, cursor

root = Tk()
root.title("Company Registration")
root.geometry("700x550")
root.config(bg="#F3F2EF")

def register_company():
    cname = company_var.get()
    email = email_var.get()
    phone = phone_var.get()
    password = pass_var.get()

    if cname == "" or email == "" or phone == "" or password == "":
        messagebox.showerror("Error", "All Fields Required")
        return

    try:
        cursor.execute(
            "INSERT INTO companies(company_name,email,password,phone) VALUES(%s,%s,%s,%s)",
            (cname,email,password,phone)
        )

        conn.commit()

        messagebox.showinfo(
            "Success",
            "Company Registered Successfully"
        )

        company_var.set("")
        email_var.set("")
        phone_var.set("")
        pass_var.set("")

    except Exception as e:
        messagebox.showerror("Error", str(e))

# ================= HEADER =================
Label(
    root,
    text="COMPANY REGISTRATION",
    font=("Arial",22,"bold"),
    bg="#0077B5",
    fg="white",
    pady=10
).pack(fill=X)

frame = Frame(root,bg="white",bd=3,relief=RIDGE)
frame.place(x=150,y=100,width=400,height=300)

company_var = StringVar()
email_var = StringVar()
phone_var = StringVar()
pass_var = StringVar()

Label(frame,text="Company Name",bg="white").grid(row=0,column=0,padx=20,pady=15)
Entry(frame,textvariable=company_var,width=25).grid(row=0,column=1)

Label(frame,text="Email",bg="white").grid(row=1,column=0,padx=20,pady=15)
Entry(frame,textvariable=email_var,width=25).grid(row=1,column=1)

Label(frame,text="Phone",bg="white").grid(row=2,column=0,padx=20,pady=15)
Entry(frame,textvariable=phone_var,width=25).grid(row=2,column=1)

Label(frame,text="Password",bg="white").grid(row=3,column=0,padx=20,pady=15)
Entry(frame,textvariable=pass_var,show="*",width=25).grid(row=3,column=1)

Button(
    frame,
    text="Register",
    font=("Arial",12,"bold"),
    bg="#0077B5",
    fg="white",
    command=register_company
).grid(row=4,columnspan=2,pady=20)

root.mainloop()