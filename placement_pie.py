from db_connect import cursor
import matplotlib.pyplot as plt

cursor.execute("SELECT COUNT(*) FROM applications WHERE status='Shortlisted'")
shortlisted = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM applications WHERE status='Selected'")
selected = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM applications WHERE status='Rejected'")
rejected = cursor.fetchone()[0]

labels = []
sizes = []

if shortlisted > 0:
    labels.append("Shortlisted")
    sizes.append(shortlisted)

if selected > 0:
    labels.append("Selected")
    sizes.append(selected)

if rejected > 0:
    labels.append("Rejected")
    sizes.append(rejected)

plt.figure(figsize=(6,6))
plt.pie(
    sizes,
    labels=labels,
    autopct="%1.1f%%",
    startangle=90
)

plt.axis("equal")

plt.title("Placement Status Distribution")

plt.show()