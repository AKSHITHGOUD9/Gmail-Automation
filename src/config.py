"""
Configuration Settings for Gmail Automation System
All system settings and constants in one place
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# =============================================================================
# GOOGLE SHEETS CONFIGURATION
# =============================================================================
SCOPES = [
    'https://spreadsheets.google.com/feeds',
    'https://www.googleapis.com/auth/drive'
]
SHEET_NAME = os.getenv('SHEET_NAME', 'Gmail Automation Tracker')
CREDENTIALS_FILE = os.getenv('CREDENTIALS_FILE', 'credentials.json')

# =============================================================================
# OPENAI CONFIGURATION
# =============================================================================
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
GPT_MODEL = 'gpt-3.5-turbo'  # Cheaper alternative for testing

# =============================================================================
# GMAIL CONFIGURATION
# =============================================================================
EMAIL_ADDRESS = os.getenv('EMAIL_ADDRESS')
EMAIL_PASSWORD = os.getenv('EMAIL_PASSWORD')  # App password
SMTP_SERVER = 'smtp.gmail.com'
SMTP_PORT = 587

# =============================================================================
# AUTOMATION SETTINGS
# =============================================================================
MAX_DAILY_EMAILS = 15
EMAIL_DELAY_SECONDS = 2
FOLLOW_UP_INTERVALS = [4, 8, 12]  # Days between follow-ups

# =============================================================================
# SCHEDULING CONFIGURATION
# =============================================================================
EMAIL_SESSIONS = [
    ("09:00", "Morning"),
    ("14:00", "Afternoon"),
    ("16:00", "Late Afternoon")
]
DAILY_REPORT_TIME = "20:00"  # 8 PM CDT
WEEKLY_SUMMARY_TIME = "18:00"  # 6 PM CDT (Sundays)

# =============================================================================
# RESUME TYPES AND DESCRIPTIONS
# =============================================================================
RESUME_TYPES = {
    'BA': 'Business Analysis and decision-making',
    'DE': 'Data Engineering and automation',
    'FS': 'Full Stack Software Engineering',
    'CE': 'Cloud Engineering and Infrastructure',
    'DBI': 'Data/BI Analysis and reporting'
}

# =============================================================================
# EMAIL TEMPLATES
# =============================================================================
EMAIL_TEMPLATES = {
    'initial': {
        'subject': 'Exploring Opportunities with {company_name}',
        'signature': 'Best regards,\nAkshith Goud Mothkuri\nPortfolio: https://akshithmothkuri.com'
    },
    'follow_up': {
        'subject': 'Following up - {company_name}',
        'signature': 'Best regards,\nAkshith Goud Mothkuri\nPortfolio: https://akshithmothkuri.com'
    }
}

# =============================================================================
# GOOGLE SHEET COLUMN NAMES
# =============================================================================
SHEET_COLUMNS = {
    'company_name': 'Company Name',
    'website': 'Website',
    'contact_email': 'Contact Email',
    'resume_type': 'Resume Type',
    'notes': 'Notes',
    'initial_email_sent_date': 'Initial Email Sent Date',
    'last_email_sent_date': 'Last Email Sent Date',
    'email_sent': 'Email Sent',
    'follow_up_count': 'Follow-up Count',
    'replied': 'Replied'
}

# =============================================================================
# RESUME PDF MAPPING
# =============================================================================
RESUME_PDF_MAPPING = {
    'BA': 'resumes/BA_Business_Analyst_Resume.pdf',
    'CE': 'resumes/CE_Cloud_Engineer_Resume.pdf', 
    'DE': 'resumes/DE_Data_Engineer_Resume.pdf',
    'DBI': 'resumes/DBI_Data_BI_Analyst_Resume.pdf',
    'FS': 'resumes/FS_Full_Stack_Software_Engineer_Resume.pdf'
}

# =============================================================================
# LOGGING CONFIGURATION
# =============================================================================
LOG_LEVEL = 'INFO'
LOG_FORMAT = '%(asctime)s - %(levelname)s - %(message)s'
LOG_FILES = {
    'automation': 'logs/gmail_automation.log',
    'scheduler': 'logs/automated_scheduler.log',
    'reports': 'logs/daily_reports.log'
} 