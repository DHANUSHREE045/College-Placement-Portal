from tkinter import *
from tkinter import ttk, messagebox
from db_connect import cursor, conn

root = Tk()
root.title("View Applicants")
root.geometry("1200x600")
root.config(bg="#F3F2EF")

# ================= HEADER =================
Label(
    root,
    text="VIEW APPLICANTS",
    font=("Arial", 22, "bold"),
    bg="#0077B5",
    fg="white"
).pack(fill=X)

# ================= TABLE =================
tree = ttk.Treeview(
    root,
    columns=("ID", "Student", "Company", "Job", "Status", "Date")
)

tree.heading("ID", text="ID")
tree.heading("Student", text="Student Name")
tree.heading("Company", text="Company Name")
tree.heading("Job", text="Job Title")
tree.heading("Status", text="Status")
tree.heading("Date", text="Applied Date")

tree["show"] = "headings"

tree.column("ID", width=80)
tree.column("Student", width=180)
tree.column("Company", width=180)
tree.column("Job", width=220)
tree.column("Status", width=120)
tree.column("Date", width=180)

tree.pack(fill=BOTH, expand=True, padx=20, pady=20)

# ================= FETCH DATA =================
def fetch_applicants():

    tree.delete(*tree.get_children())

    cursor.execute("""
    SELECT id,
           student_name,
           company_name,
           job_title,
           status,
           applied_date
    FROM applications
    """)

    rows = cursor.fetchall()

    for row in rows:
        tree.insert("", END, values=row)

# ================= UPDATE STATUS =================
def update_status(new_status):

    selected = tree.focus()

    if selected == "":
        messagebox.showerror(
            "Error",
            "Select an Applicant First"
        )
        return

    values = tree.item(selected, "values")

    app_id = values[0]

    cursor.execute(
        "UPDATE applications SET status=%s WHERE id=%s",
        (new_status, app_id)
    )

    conn.commit()

    messagebox.showinfo(
        "Success",
        f"Status Updated To {new_status}"
    )

    fetch_applicants()

# ================= BUTTONS =================
btn_frame = Frame(root, bg="#F3F2EF")
btn_frame.pack(pady=10)

Button(
    btn_frame,
    text="Shortlist",
    bg="orange",
    fg="white",
    font=("Arial", 12, "bold"),
    command=lambda: update_status("Shortlisted")
).grid(row=0, column=0, padx=10)

Button(
    btn_frame,
    text="Select",
    bg="green",
    fg="white",
    font=("Arial", 12, "bold"),
    command=lambda: update_status("Selected")
).grid(row=0, column=1, padx=10)

Button(
    btn_frame,
    text="Reject",
    bg="red",
    fg="white",
    font=("Arial", 12, "bold"),
    command=lambda: update_status("Rejected")
).grid(row=0, column=2, padx=10)

# ================= LOAD DATA =================
fetch_applicants()

root.mainloop()