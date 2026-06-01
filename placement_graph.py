from db_connect import cursor
import matplotlib.pyplot as plt

# ================= DATABASE COUNTS =================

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

# ================= BAR GRAPH =================

labels = [
    "Students",
    "Companies",
    "Jobs",
    "Applications",
    "Shortlisted",
    "Selected",
    "Rejected"
]

values = [
    students,
    companies,
    jobs,
    applications,
    shortlisted,
    selected,
    rejected
]

plt.figure(figsize=(10, 6))
plt.bar(labels, values)

plt.title("College Placement Portal Analytics")
plt.xlabel("Categories")
plt.ylabel("Count")

plt.tight_layout()
plt.show()