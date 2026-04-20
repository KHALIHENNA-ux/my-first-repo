# Automated Email Scheduler 📧

A Python script that sends personalized, scheduled emails to a contact list automatically.

## What it does
- Reads contacts from a CSV file
- Personalizes each email with the recipient's name
- Sends emails daily at a scheduled time (default: 09:00 AM)
- Logs success/failure for every email sent

## Real-world use cases
- Daily reports to a team
- Scheduled newsletters
- Automated follow-ups for clients

## Setup

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure credentials
```bash
cp env.example .env
# Edit .env with your Gmail address and App Password
```

> **Gmail App Password:** Go to Google Account → Security → 2-Step Verification → App Passwords

### 3. Add your contacts
Edit `contacts.csv`:
```csv
name,email
Ahmed,ahmed@example.com
Sara,sara@example.com
```

### 4. Run

**Test immediately:**
```bash
python email_scheduler.py --now
```

**Run on schedule (daily at 09:00):**
```bash
python email_scheduler.py
```

## Project structure
```
email-automation/
├── email_scheduler.py   # Main script
├── contacts.csv         # Your contact list
├── requirements.txt     # Dependencies
├── env.example          # Credentials template
└── README.md
```

## Skills demonstrated
- Python scripting & OOP
- SMTP email automation
- CSV data processing
- Task scheduling
- Environment variable security

---
Built by [KHALIHENNA Ameur hadad](https://github.com/KHALIHENNA-ux) · Open to freelance projects
