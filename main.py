import pandas as pd
import os
from datetime import datetime

# Create folders
os.makedirs("outputs", exist_ok=True)
os.makedirs("logs", exist_ok=True)

# Load data
contacts = pd.read_csv("data/contacts.csv")
reminders = pd.read_csv("data/reminders.csv")

# Load template
with open("templates/email_template.txt", "r") as f:
    template = f.read()

results = []

print("\n===== EMAIL AUTOMATION SYSTEM =====\n")

# Process emails
for index, row in reminders.iterrows():

    email_content = template.format(
        name=row["name"],
        subject=row["subject"],
        message=row["message"]
    )

    print(f"\nSending Email To: {row['name']}")
    print(email_content)

    results.append({
        "Name": row["name"],
        "Subject": row["subject"],
        "Status": "Sent",
        "Time": datetime.now()
    })

# Save report
df = pd.DataFrame(results)

df.to_csv("outputs/email_report.csv", index=False)

print("\nReport Generated Successfully!")

print("\nPROJECT COMPLETED 🚀")