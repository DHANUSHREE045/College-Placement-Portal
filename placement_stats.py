from tkinter import *
from db_connect import cursor
import os

root = Tk()
root.title("Placement Analytics")
root.geometry("1000x600")
root.config(bg="#F3F2EF")

# ================= HEADER =================
Label(
    root,
    text="PLACEMENT ANALYTICS",
    font=("Arial", 24, "bold"),
    bg="#0077B5",
    fg="white",
    pady=10
).pack(fill=X)

# ================= DATABASE DATA =================

cursor.execute("SELECT COUNT(*) FROM applications")
applications = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM applications WHERE status='Shortlisted'")
shortlisted = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM applications WHERE status='Selected'")
selected = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM applications WHERE status='Rejected'")
rejected = cursor.fetchone()[0]

placement_rate = 0

if applications > 0:
    placement_rate = (selected / applications) * 100

# ================= CARDS =================

card_frame = Frame(root, bg="#F3F2EF")
card_frame.pack(pady=40)

# Applications
Label(
    card_frame,
    text=f"Applications\n{applications}",
    font=("Arial",16,"bold"),
    bg="white",
    width=18,
    height=4,
    relief=RIDGE
).grid(row=0,column=0,padx=20,pady=20)

# Shortlisted
Label(
    card_frame,
    text=f"Shortlisted\n{shortlisted}",
    font=("Arial",16,"bold"),
    bg="white",
    width=18,
    height=4,
    relief=RIDGE
).grid(row=0,column=1,padx=20,pady=20)

# Selected
Label(
    card_frame,
    text=f"Selected\n{selected}",
    font=("Arial",16,"bold"),
    bg="white",
    width=18,
    height=4,
    relief=RIDGE
).grid(row=0,column=2,padx=20,pady=20)

# Rejected
Label(
    card_frame,
    text=f"Rejected\n{rejected}",
    font=("Arial",16,"bold"),
    bg="white",
    width=18,
    height=4,
    relief=RIDGE
).grid(row=0,column=3,padx=20,pady=20)

# Placement Rate
Label(
    root,
    text=f"Placement Rate : {placement_rate:.2f}%",
    font=("Arial",20,"bold"),
    bg="#F3F2EF",
    fg="green"
).pack(pady=20)

# ================= GRAPH BUTTONS =================

btn_frame = Frame(root, bg="#F3F2EF")
btn_frame.pack(pady=20)

Button(
    btn_frame,
    text="Show Bar Graph",
    font=("Arial",12,"bold"),
    bg="#0077B5",
    fg="white",
    width=20,
    command=lambda: os.system("python placement_graph.py")
).grid(row=0,column=0,padx=20)

Button(
    btn_frame,
    text="Show Pie Chart",
    font=("Arial",12,"bold"),
    bg="#0077B5",
    fg="white",
    width=20,
    command=lambda: os.system("python placement_pie.py")
).grid(row=0,column=1,padx=20)

root.mainloop()