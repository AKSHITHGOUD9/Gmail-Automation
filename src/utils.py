"""
Utility Functions for Gmail Automation System
Helper functions for resume management, email formatting, and system utilities
"""

import os
import logging
from datetime import datetime, timedelta
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
from typing import Dict, List, Optional, Tuple
from .config import RESUME_PDF_MAPPING, LOG_FILES
from .data import RESUME_CONTENT, CONTACT_INFO, EDUCATION, CERTIFICATIONS

logger = logging.getLogger(__name__)

# =============================================================================
# RESUME MANAGEMENT UTILITIES
# =============================================================================

def create_resume_folder() -> str:
    """Create resumes folder if it doesn't exist"""
    resume_folder = "resumes"
    if not os.path.exists(resume_folder):
        os.makedirs(resume_folder)
        logger.info(f"Created resume folder: {resume_folder}")
    return resume_folder

def get_resume_pdf_path(resume_type: str) -> str:
    """Get the full path for a given resume type"""
    if resume_type not in RESUME_PDF_MAPPING:
        raise ValueError(f"Invalid resume type: {resume_type}")
    return RESUME_PDF_MAPPING[resume_type]

def check_resume_exists(resume_type: str) -> bool:
    """Check if a specific PDF resume exists"""
    try:
        pdf_path = get_resume_pdf_path(resume_type)
        return os.path.exists(pdf_path)
    except ValueError:
        return False

def list_available_resumes() -> Dict[str, Dict[str, any]]:
    """List status of all expected PDF resumes"""
    create_resume_folder()
    
    available_resumes = {}
    for resume_type, pdf_path in RESUME_PDF_MAPPING.items():
        exists = os.path.exists(pdf_path)
        available_resumes[resume_type] = {
            'exists': exists,
            'path': pdf_path,
            'name': RESUME_CONTENT[resume_type]['name'] if resume_type in RESUME_CONTENT else resume_type
        }
    
    return available_resumes

def attach_resume_to_email(message: MIMEMultipart, resume_type: str) -> bool:
    """Attach resume PDF to email message"""
    try:
        pdf_path = get_resume_pdf_path(resume_type)
        
        if not os.path.exists(pdf_path):
            logger.warning(f"Resume PDF not found: {pdf_path}")
            return False
        
        with open(pdf_path, "rb") as attachment:
            part = MIMEBase('application', 'octet-stream')
            part.set_payload(attachment.read())
        
        encoders.encode_base64(part)
        part.add_header(
            'Content-Disposition',
            f'attachment; filename= {os.path.basename(pdf_path)}'
        )
        
        message.attach(part)
        logger.info(f"Successfully attached resume: {pdf_path}")
        return True
        
    except Exception as e:
        logger.error(f"Failed to attach resume: {e}")
        return False

def setup_resume_files() -> str:
    """Provide instructions for setting up resume PDF files"""
    instructions = """
📎 RESUME PDF SETUP INSTRUCTIONS:

1. Create a 'resumes' folder in your project directory
2. Add your PDF resume files with these exact names:

   • BA_Business_Analyst_Resume.pdf
   • CE_Cloud_Engineer_Resume.pdf  
   • DE_Data_Engineer_Resume.pdf
   • DBI_Data_BI_Analyst_Resume.pdf
   • FS_Full_Stack_Software_Engineer_Resume.pdf

3. Place all PDF files in the 'resumes' folder
4. Run the system to automatically attach the correct resume to each email

The system will automatically detect which PDFs are available and attach the appropriate resume based on the resume type specified in your Google Sheet.
"""
    return instructions

def check_resume_setup() -> str:
    """Check and report on resume PDF setup status"""
    available_resumes = list_available_resumes()
    
    report = "📎 RESUME PDF STATUS:\n\n"
    found_count = 0
    
    for resume_type, info in available_resumes.items():
        status = "✅ AVAILABLE" if info['exists'] else "❌ MISSING"
        report += f"• {resume_type} ({info['name']}): {status}\n"
        if info['exists']:
            found_count += 1
    
    report += f"\n📊 SUMMARY: {found_count}/5 PDFs available"
    
    if found_count == 5:
        report += "\n🎉 All resume PDFs are ready!"
    elif found_count > 0:
        report += f"\n⚠️  {5 - found_count} PDFs still needed"
    else:
        report += "\n❌ No resume PDFs found. Please add your PDF files."
    
    return report

# =============================================================================
# EMAIL FORMATTING UTILITIES
# =============================================================================

def format_training_examples(examples: List[Dict]) -> str:
    """Format email training examples for GPT prompt"""
    if not examples:
        return "No training examples available."
    
    formatted = ""
    for i, example in enumerate(examples[:3], 1):  # Limit to 3 examples
        formatted += f"\nEXAMPLE {i}:\n"
        formatted += f"Company: {example.get('company', 'Unknown')}\n"
        formatted += f"Resume Type: {example.get('resume_type', 'Unknown')}\n"
        formatted += f"Email Body:\n{example.get('body', '')}\n"
        formatted += "-" * 50 + "\n"
    
    return formatted

def format_company_patterns(company_type: str) -> str:
    """Format company research patterns for GPT prompt"""
    from .data import COMPANY_RESEARCH_PATTERNS
    
    patterns = COMPANY_RESEARCH_PATTERNS.get(company_type, {})
    
    if not patterns:
        return "No specific patterns for this company type."
    
    formatted = f"Company Type: {company_type}\n"
    formatted += f"Keywords to focus on: {', '.join(patterns.get('keywords', []))}\n"
    formatted += f"Focus Areas: {', '.join(patterns.get('focus_areas', []))}\n"
    formatted += f"Tone: {patterns.get('tone', 'professional')}\n"
    
    return formatted

def determine_company_type(company_context: str) -> str:
    """Analyze company context to determine company type"""
    context_lower = company_context.lower()
    
    # Define keywords for each company type
    type_keywords = {
        'tech_startup': ['startup', 'funding', 'series', 'scale', 'growth', 'innovation'],
        'consulting': ['consulting', 'client', 'service', 'solution', 'delivery'],
        'enterprise': ['enterprise', 'large-scale', 'infrastructure', 'compliance'],
        'local_business': ['local', 'community', 'regional', 'small business'],
        'automotive': ['automotive', 'dealership', 'car', 'vehicle', 'sales']
    }
    
    # Count keyword matches for each type
    type_scores = {}
    for company_type, keywords in type_keywords.items():
        score = sum(1 for keyword in keywords if keyword in context_lower)
        type_scores[company_type] = score
    
    # Return the type with highest score, default to tech_startup
    best_type = max(type_scores, key=type_scores.get)
    return best_type if type_scores[best_type] > 0 else 'tech_startup'

# =============================================================================
# SYSTEM UTILITIES
# =============================================================================

def setup_logging(log_type: str = 'automation') -> None:
    """Setup logging configuration"""
    import os
    
    # Create logs directory
    os.makedirs('logs', exist_ok=True)
    
    # Configure logging
    log_file = LOG_FILES.get(log_type, 'logs/gmail_automation.log')
    
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_file),
            logging.StreamHandler()
        ]
    )

def validate_environment() -> Tuple[bool, List[str]]:
    """Validate that all required environment variables are set"""
    from .config import OPENAI_API_KEY, EMAIL_ADDRESS, EMAIL_PASSWORD, CREDENTIALS_FILE
    
    missing_vars = []
    
    if not OPENAI_API_KEY:
        missing_vars.append("OPENAI_API_KEY")
    if not EMAIL_ADDRESS:
        missing_vars.append("EMAIL_ADDRESS")
    if not EMAIL_PASSWORD:
        missing_vars.append("EMAIL_PASSWORD")
    if not os.path.exists(CREDENTIALS_FILE):
        missing_vars.append(f"Google credentials file: {CREDENTIALS_FILE}")
    
    return len(missing_vars) == 0, missing_vars

def get_system_status() -> Dict[str, any]:
    """Get comprehensive system status"""
    status = {
        'environment_valid': False,
        'missing_vars': [],
        'resume_status': {},
        'log_files': {},
        'timestamp': datetime.now().isoformat()
    }
    
    # Check environment
    env_valid, missing_vars = validate_environment()
    status['environment_valid'] = env_valid
    status['missing_vars'] = missing_vars
    
    # Check resume status
    status['resume_status'] = list_available_resumes()
    
    # Check log files
    for log_type, log_file in LOG_FILES.items():
        status['log_files'][log_type] = os.path.exists(log_file)
    
    return status

def format_system_status(status: Dict[str, any]) -> str:
    """Format system status for display"""
    report = f"🔧 SYSTEM STATUS - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
    report += "=" * 60 + "\n\n"
    
    # Environment status
    if status['environment_valid']:
        report += "✅ Environment: All variables configured\n"
    else:
        report += "❌ Environment: Missing variables\n"
        for var in status['missing_vars']:
            report += f"   • {var}\n"
    
    # Resume status
    resume_count = sum(1 for info in status['resume_status'].values() if info['exists'])
    report += f"\n📎 Resume PDFs: {resume_count}/5 available\n"
    
    # Log files
    log_count = sum(status['log_files'].values())
    report += f"📝 Log files: {log_count}/{len(status['log_files'])} created\n"
    
    return report

# =============================================================================
# DATA VALIDATION UTILITIES
# =============================================================================

def validate_resume_type(resume_type: str) -> bool:
    """Validate if resume type is supported"""
    return resume_type in RESUME_CONTENT

def validate_email_data(row: Dict[str, str]) -> Tuple[bool, List[str]]:
    """Validate email data from Google Sheet row"""
    from .config import SHEET_COLUMNS
    
    required_fields = [SHEET_COLUMNS['company_name'], SHEET_COLUMNS['contact_email'], SHEET_COLUMNS['resume_type']]
    missing_fields = []
    
    for field in required_fields:
        if not row.get(field):
            missing_fields.append(field)
    
    # Validate resume type
    if row.get(SHEET_COLUMNS['resume_type']) and not validate_resume_type(row[SHEET_COLUMNS['resume_type']]):
        missing_fields.append('Invalid Resume Type')
    
    return len(missing_fields) == 0, missing_fields

def should_send_email(row: Dict[str, str], max_daily: int = 15) -> Tuple[bool, str]:
    """Determine if email should be sent based on row data"""
    from datetime import datetime, timedelta
    from .config import SHEET_COLUMNS
    
    today = datetime.now().date()
    
    # Check if email already sent
    email_sent = row.get(SHEET_COLUMNS['email_sent'], '')
    last_email_sent = row.get(SHEET_COLUMNS['last_email_sent_date'], '')
    follow_up_count = int(row.get(SHEET_COLUMNS['follow_up_count'], 0) or 0)
    replied = row.get(SHEET_COLUMNS['replied'], 'N')
    
    # If replied, don't send more emails
    if replied == 'Y':
        return False, "Already replied"
    
    # If email sent but no last email date, treat as ready for follow-up
    if email_sent == 'Y' and not last_email_sent:
        if follow_up_count < 3:
            return True, f"Follow-up #{follow_up_count + 1} (no last date)"
        else:
            return False, "Maximum follow-ups reached"
    
    # If email sent and has last email date
    if email_sent == 'Y' and last_email_sent:
        if follow_up_count >= 3:
            return False, "Maximum follow-ups reached"
        
        try:
            last_date = datetime.strptime(last_email_sent, '%Y-%m-%d').date()
            days_since = (today - last_date).days
            
            if days_since >= 4:  # Follow-up interval
                return True, f"Follow-up #{follow_up_count + 1}"
            else:
                return False, f"Not ready for follow-up (last sent {days_since} days ago)"
        except:
            return False, "Invalid last email date format"
    
    # If email not sent, can send initial email
    elif email_sent != 'Y':
        return True, "Initial email"
    
    return False, "Unknown reason"

# =============================================================================
# EMAIL CONTENT UTILITIES
# =============================================================================

def build_email_subject(company_name: str, email_type: str = 'initial') -> str:
    """Build email subject line"""
    from .config import EMAIL_TEMPLATES
    
    template = EMAIL_TEMPLATES.get(email_type, EMAIL_TEMPLATES['initial'])
    return template['subject'].format(company_name=company_name)

def build_email_signature() -> str:
    """Build email signature"""
    signature = f"""
Warm regards,
{CONTACT_INFO['name']}
{CONTACT_INFO['email']} | {CONTACT_INFO['phone']}
{CONTACT_INFO['location']} | {CONTACT_INFO['portfolio']}
{CONTACT_INFO['linkedin']} | {CONTACT_INFO['github']}
"""
    return signature.strip()

def format_resume_content_for_prompt(resume_type: str) -> str:
    """Format resume content for GPT prompt"""
    if resume_type not in RESUME_CONTENT:
        return "Resume content not available."
    
    content = RESUME_CONTENT[resume_type]
    
    formatted = f"""
RESUME CONTENT FOR {resume_type}:
- Name: {content['name']}
- Title: {content['title']}
- Summary: {content['summary']}
- Key Experience: {', '.join(content['key_experience'][:3])}
- Skills: {', '.join(content['skills'][:8])}
- Focus: {content['focus']}
- Experience: {content['experience_years']}
"""
    return formatted

def enhance_notes_with_context(notes: str, company_context: str, company_type: str) -> str:
    """Enhance notes with additional context for better email generation"""
    if not notes:
        return notes
    
    enhanced_notes = notes
    
    # Add date context if not present
    if "date" not in notes.lower() and "time" not in notes.lower():
        enhanced_notes += f" (Include relevant dates from your experience timeline)"
    
    # Add company similarity context
    if "similar" in notes.lower() or "other links" in notes.lower():
        enhanced_notes += f" (Research and mention 2-3 specific smaller companies in the {company_type} industry that you've worked with)"
    
    # Add uniqueness context
    if "unique" in notes.lower():
        enhanced_notes += " (Make this email highly distinctive and creative)"
    
    return enhanced_notes

def get_relevant_dates_for_company(company_context: str, resume_type: str) -> str:
    """Get relevant dates for email content based on company and resume type"""
    current_year = datetime.now().year
    
    # Base dates from experience
    dates = {
        'experience_start': f"{current_year - 4}",
        'masters_start': "2023",
        'masters_end': "2025",
        'bachelors_start': "2019", 
        'bachelors_end': "2023"
    }
    
    # Add resume-specific dates
    if resume_type == 'FS':
        dates['recent_project'] = f"{current_year - 1}"
        dates['react_experience'] = f"{current_year - 2}"
    elif resume_type == 'DE':
        dates['data_project'] = f"{current_year - 1}"
        dates['pipeline_experience'] = f"{current_year - 2}"
    elif resume_type == 'BA':
        dates['analysis_project'] = f"{current_year - 1}"
        dates['stakeholder_project'] = f"{current_year - 2}"
    
    return f"Relevant dates: {', '.join([f'{k}: {v}' for k, v in dates.items()])}" 