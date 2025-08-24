import smtplib
from email.message import EmailMessage

# Email content
email = EmailMessage()
email['From'] = "you@example.com"
email['To'] = "team@example.com"
email['Subject'] = "Weekly Sales Report"
email.set_content("Please find the weekly report attached.")

# Attach the Excel file
with open("weekly_report.xlsx", "rb") as f:
    email.add_attachment(f.read(),
                         maintype='application',
                         subtype='vnd.openxmlformats-officedocument.spreadsheetml.sheet',
                         filename="weekly_report.xlsx")

# Send the email
with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
    smtp.login("you@example.com", "your_app_password")
    smtp.send_message(email)
