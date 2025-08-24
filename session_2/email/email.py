#!/usr/bin/env python3
"""
email_automation.py
Send automated emails with subject, body, and optional attachments.

Examples:
  python email_automation.py --to someone@example.com --subject "Hello" --body "This is a test email"
  python email_automation.py --to user@example.com --subject "Report" --body "See attached" --attach report.pdf
"""

import smtplib
import argparse
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
from pathlib import Path


def send_email(sender, password, recipient, subject, body, attachment=None, smtp_server="smtp.gmail.com", port=587):
    try:
        # Create message
        msg = MIMEMultipart()
        msg["From"] = sender
        msg["To"] = recipient
        msg["Subject"] = subject

        # Attach body
        msg.attach(MIMEText(body, "plain"))

        # Attach file (optional)
        if attachment:
            filepath = Path(attachment)
            if filepath.exists():
                with open(filepath, "rb") as f:
                    part = MIMEBase("application", "octet-stream")
                    part.set_payload(f.read())
                encoders.encode_base64(part)
                part.add_header("Content-Disposition", f"attachment; filename={filepath.name}")
                msg.attach(part)
            else:
                print(f"⚠️ Attachment not found: {attachment}")

        # Connect to SMTP server
        server = smtplib.SMTP(smtp_server, port)
        server.starttls()  # secure connection
        server.login(sender, password)
        server.sendmail(sender, recipient, msg.as_string())
        server.quit()

        print(f"✅ Email sent to {recipient}")

    except Exception as e:
        print(f"❌ Failed to send email: {e}")


def main():
    parser = argparse.ArgumentParser(description="Email Automation Tool")
    parser.add_argument("--from", dest="sender", required=True, help="Sender email address")
    parser.add_argument("--password", required=True, help="Email password (or app password)")
    parser.add_argument("--to", required=True, help="Recipient email address")
    parser.add_argument("--subject", required=True, help="Email subject")
    parser.add_argument("--body", required=True, help="Email body")
    parser.add_argument("--attach", help="Optional file to attach")
    parser.add_argument("--smtp", default="smtp.gmail.com", help="SMTP server (default: Gmail)")
    parser.add_argument("--port", type=int, default=587, help="SMTP port (default: 587)")

    args = parser.parse_args()

    send_email(
        sender=args.sender,
        password=args.password,
        recipient=args.to,
        subject=args.subject,
        body=args.body,
        attachment=args.attach,
        smtp_server=args.smtp,
        port=args.port
    )


if __name__ == "__main__":
    main()
