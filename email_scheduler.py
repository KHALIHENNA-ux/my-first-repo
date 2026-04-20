import smtplib
import csv
import schedule
import time
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
import os

# ============================================================
#   Email Automation Script
#   Author: KHALIHENNA Ameur Hadad
#   GitHub: github.com/KHALIHENNA-ux
# ============================================================

# --- CONFIG (edit this section) ---
EMAIL_ADDRESS = os.environ.get("EMAIL_USER", "your_email@gmail.com")
EMAIL_PASSWORD = os.environ.get("EMAIL_PASS", "your_app_password")
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

# --- Load contacts from CSV ---
def load_contacts(filepath="contacts.csv"):
    contacts = []
    with open(filepath, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            contacts.append(row)
    return contacts

# --- Build email message ---
def build_email(to_name, to_email, subject, body_template):
    msg = MIMEMultipart()
    msg["From"] = EMAIL_ADDRESS
    msg["To"] = to_email
    msg["Subject"] = subject

    # Personalize the body
    body = body_template.replace("{{name}}", to_name)
    msg.attach(MIMEText(body, "plain"))
    return msg

# --- Send email ---
def send_email(msg, to_email):
    try:
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            server.sendmail(EMAIL_ADDRESS, to_email, msg.as_string())
        print(f"[{datetime.now().strftime('%H:%M:%S')}] ✅ Sent to {to_email}")
    except Exception as e:
        print(f"[{datetime.now().strftime('%H:%M:%S')}] ❌ Failed {to_email}: {e}")

# --- Main job ---
def send_campaign():
    print(f"\n📧 Campaign started at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    subject = "Hello from Python Automation!"
    body_template = """Hi {{name}},

This email was sent automatically using a Python script.

If you're reading this, automation is working perfectly!

Best regards,
Ameur
"""
    contacts = load_contacts("contacts.csv")
    print(f"📋 Found {len(contacts)} contacts")

    for contact in contacts:
        msg = build_email(
            to_name=contact["name"],
            to_email=contact["email"],
            subject=subject,
            body_template=body_template
        )
        send_email(msg, contact["email"])
        time.sleep(2)  # avoid spam filters

    print(f"✅ Campaign finished. {len(contacts)} emails processed.\n")

# --- Schedule ---
def run_scheduler():
    print("⏰ Scheduler running...")
    print("   Emails will be sent daily at 09:00 AM")
    print("   Press Ctrl+C to stop\n")

    schedule.every().day.at("09:00").do(send_campaign)

    # Uncomment below to also run immediately on start:
    # send_campaign()

    while True:
        schedule.run_pending()
        time.sleep(60)

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "--now":
        send_campaign()  # run immediately for testing
    else:
        run_scheduler()  # run on schedule
