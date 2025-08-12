"""
Gmail Automation Engine
Main automation system for email outreach with AI-powered personalization
"""

import gspread
import logging
import time
import requests
from datetime import datetime, timedelta
from oauth2client.service_account import ServiceAccountCredentials
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import smtplib
from openai import OpenAI
from bs4 import BeautifulSoup
from typing import Dict, List, Optional, Tuple

from .config import *
from .data import *
from .utils import *

logger = logging.getLogger(__name__)

class GmailAutomation:
    """Main automation class for Gmail outreach"""
    
    def __init__(self):
        """Initialize the automation system"""
        self.setup_google_sheets()
        self.setup_openai()
        self.setup_gmail()
        self.emails_sent_today = 0
        
    def setup_google_sheets(self):
        """Initialize Google Sheets connection"""
        try:
            creds = ServiceAccountCredentials.from_json_keyfile_name(CREDENTIALS_FILE, SCOPES)
            self.client = gspread.authorize(creds)
            self.sheet = self.client.open(SHEET_NAME).sheet1
            logger.info("Google Sheets connection established")
        except Exception as e:
            logger.error(f"Failed to connect to Google Sheets: {e}")
            raise
    
    def setup_openai(self):
        """Initialize OpenAI client"""
        try:
            self.client = OpenAI(api_key=OPENAI_API_KEY, max_retries=3)
            logger.info("OpenAI client initialized")
        except Exception as e:
            logger.error(f"Failed to initialize OpenAI: {e}")
            raise
    
    def setup_gmail(self):
        """Test Gmail connection"""
        try:
            with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
                server.starttls()
                server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            logger.info("Gmail connection established")
        except Exception as e:
            logger.error(f"Failed to connect to Gmail: {e}")
            raise
    
    def scrape_company_website(self, website: str) -> str:
        """Scrape company website for context"""
        try:
            if not website or not website.startswith('http'):
                return f"Visit {website} for more details about the company."
            
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            
            response = requests.get(website, headers=headers, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Remove script and style elements
            for script in soup(["script", "style"]):
                script.decompose()
            
            # Get text content
            text = soup.get_text()
            
            # Clean up text
            lines = (line.strip() for line in text.splitlines())
            chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
            text = ' '.join(chunk for chunk in chunks if chunk)
            
            # Limit to 2000 characters
            return text[:2000] + "..." if len(text) > 2000 else text
            
        except Exception as e:
            logger.warning(f"Failed to scrape website {website}: {e}")
            return f"Visit {website} for more details about the company."
    
    def generate_email_with_gpt(self, company_name: str, website: str, resume_type: str, 
                               email_type: str = 'initial', row: Optional[Dict] = None) -> str:
        """Generate personalized email using GPT with training data"""
        try:
            # Scrape company website
            company_context = self.scrape_company_website(website)
            
            # Determine company type
            company_type = determine_company_type(company_context)
            
            # Get resume content
            resume_content = RESUME_CONTENT.get(resume_type, {})
            
            # Get training examples for this company type
            examples = EMAIL_EXAMPLES.get(company_type, EMAIL_EXAMPLES.get('tech_startup', []))
            
            # Get notes from the row if available and enhance them
            notes = row.get('Notes', '').strip() if row else ''
            enhanced_notes = enhance_notes_with_context(notes, company_context, company_type)
            
            # Get relevant dates
            relevant_dates = get_relevant_dates_for_company(company_context, resume_type)
            
            # Build comprehensive prompt with enhanced notes handling
            prompt = f"""
You are an expert email writer specializing in job outreach. You have been trained on successful email examples and understand how to create personalized, compelling outreach emails.

COMPANY INFORMATION:
- Company Name: {company_name}
- Website: {website}
- Company Context: {company_context}
- Company Type: {company_type}
- Notes: {enhanced_notes if enhanced_notes else 'No specific notes provided'}
- Relevant Dates: {relevant_dates}

CANDIDATE RESUME INFORMATION:
- Name: {CONTACT_INFO['name']}
- Title: {resume_content.get('title', '')}
- Professional Summary: {resume_content.get('summary', '')}
- Key Experience: {', '.join(resume_content.get('key_experience', [])[:3])}
- Skills: {', '.join(resume_content.get('skills', [])[:8])}
- Focus: {resume_content.get('focus', '')}
- Experience: {resume_content.get('experience_years', '4+ years of experience')}

CONTACT INFORMATION:
- Email: {CONTACT_INFO['email']}
- Phone: {CONTACT_INFO['phone']}
- Location: {CONTACT_INFO['location']}
- Portfolio: {CONTACT_INFO['portfolio']}

EDUCATION:
- {EDUCATION['masters']['degree']} from {EDUCATION['masters']['school']} ({EDUCATION['masters']['gpa']})
- {EDUCATION['bachelors']['degree']} from {EDUCATION['bachelors']['school']} ({EDUCATION['bachelors']['gpa']})

CERTIFICATIONS:
{', '.join(CERTIFICATIONS[:5])}

TRAINING EXAMPLES (Study these successful email patterns):
{format_training_examples(examples)}

COMPANY RESEARCH PATTERNS:
{format_company_patterns(company_type)}

EMAIL REQUIREMENTS:
1. Use the tone and style from the training examples above
2. Make it highly personalized based on the company context
3. Connect your specific experience and skills to what the company does
4. Mention relevant skills from your resume that align with their needs
5. Include your portfolio link naturally
6. End with: "If you're open to a quick call or chat, I can set up a meeting that works best for you."
7. Use your signature: "Warm regards, Akshith Goud Mothkuri" with contact info
8. CRITICAL NOTES HANDLING: If notes are provided, you MUST incorporate them prominently and naturally into the email content. Pay special attention to:
   - If notes mention "other links of companies similar to that, but smaller", include specific examples of similar companies you've worked with
   - If notes mention "keep it very unique", make the email highly distinctive and creative
   - If notes mention dates or timeframes, include relevant dates naturally
9. Write ONLY the email body - NO subject line

SPECIAL INSTRUCTIONS FOR NOTES:
- If notes mention including links to similar companies, research and mention 2-3 specific smaller companies in the same industry
- If notes mention "very unique", make the email stand out with creative language and approach
- If notes mention dates, include relevant dates (project completion dates, experience timelines, etc.)
- Always prioritize the notes content and make it a central part of the email
- For company similarity requests, mention specific smaller companies you've worked with in the same industry
- Include relevant dates from your experience timeline naturally in the email

Write a compelling, personalized email body that follows the successful patterns from the training examples. Make it feel authentic and tailored to this specific company, using your actual resume content and experience. CRITICALLY: If notes are provided, they should be the PRIMARY focus of the email content, not just mentioned in passing. The notes should drive the main narrative of the email.
"""
            
            # Generate email with GPT
            response = self.client.chat.completions.create(
                model=GPT_MODEL,
                messages=[
                    {"role": "system", "content": "You are an expert email writer who creates personalized, compelling outreach emails."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=1000
            )
            
            email_body = response.choices[0].message.content.strip()
            logger.info(f"Generated email for {company_name} using {resume_type} resume")
            
            return email_body
            
        except Exception as e:
            logger.error(f"Failed to generate email with GPT: {e}")
            raise
    
    def send_email(self, to_email: str, subject: str, body: str, resume_type: Optional[str] = None) -> bool:
        """Send email with optional resume attachment"""
        try:
            message = MIMEMultipart()
            message['From'] = EMAIL_ADDRESS
            message['To'] = to_email
            message['Subject'] = subject
            
            # Add email body
            message.attach(MIMEText(body, 'plain'))
            
            # Attach resume if specified
            if resume_type:
                attach_resume_to_email(message, resume_type)
            
            # Send email
            with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
                server.starttls()
                server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
                server.sendmail(EMAIL_ADDRESS, to_email, message.as_string())
            
            logger.info(f"Email sent successfully to {to_email}")
            return True
            
        except Exception as e:
            logger.error(f"Failed to send email to {to_email}: {e}")
            return False
    
    def get_sheet_data(self) -> List[Dict]:
        """Get all data from Google Sheet"""
        try:
            return self.sheet.get_all_records()
        except Exception as e:
            logger.error(f"Failed to get sheet data: {e}")
            return []
    
    def update_sheet_cell(self, row_index: int, column_name: str, value: str) -> bool:
        """Update a specific cell in the Google Sheet"""
        try:
            # Find column index
            headers = self.sheet.row_values(1)
            if column_name not in headers:
                logger.error(f"Column '{column_name}' not found in sheet")
                return False
            
            col_index = headers.index(column_name) + 1
            self.sheet.update_cell(row_index + 2, col_index, value)  # +2 because sheet is 1-indexed and has header
            return True
            
        except Exception as e:
            logger.error(f"Failed to update sheet cell: {e}")
            return False
    
    def process_emails(self) -> Dict[str, int]:
        """Process emails for all eligible companies"""
        try:
            rows = self.get_sheet_data()
            emails_sent = 0
            errors = 0
            
            logger.info(f"Processing {len(rows)} companies from sheet")
            
            for i, row in enumerate(rows):
                try:
                    # Validate row data
                    is_valid, missing_fields = validate_email_data(row)
                    if not is_valid:
                        logger.warning(f"Row {i+1} has missing fields: {missing_fields}")
                        continue
                    
                    # Check if email should be sent
                    should_send, reason = should_send_email(row, MAX_DAILY_EMAILS)
                    
                    if should_send and self.emails_sent_today < MAX_DAILY_EMAILS:
                        try:
                            from .config import SHEET_COLUMNS
                            
                            # Generate email
                            email_body = self.generate_email_with_gpt(
                                row[SHEET_COLUMNS['company_name']],
                                row[SHEET_COLUMNS['website']],
                                row[SHEET_COLUMNS['resume_type']],
                                'follow_up' if row.get(SHEET_COLUMNS['email_sent']) == 'Y' else 'initial',
                                row
                            )
                            
                            # Build subject line
                            subject = build_email_subject(
                                row[SHEET_COLUMNS['company_name']],
                                'follow_up' if row.get(SHEET_COLUMNS['email_sent']) == 'Y' else 'initial'
                            )
                            
                            # Send email
                            if self.send_email(row[SHEET_COLUMNS['contact_email']], subject, email_body, row[SHEET_COLUMNS['resume_type']]):
                                emails_sent += 1
                                self.emails_sent_today += 1
                                
                                # Update sheet
                                today = datetime.now().strftime('%Y-%m-%d')
                                
                                from .config import SHEET_COLUMNS
                                
                                if row.get(SHEET_COLUMNS['email_sent']) != 'Y':
                                    # First email
                                    self.update_sheet_cell(i, SHEET_COLUMNS['initial_email_sent_date'], today)
                                    self.update_sheet_cell(i, SHEET_COLUMNS['email_sent'], 'Y')
                                else:
                                    # Follow-up email
                                    follow_up_count = int(row.get(SHEET_COLUMNS['follow_up_count'], 0) or 0) + 1
                                    self.update_sheet_cell(i, SHEET_COLUMNS['follow_up_count'], str(follow_up_count))
                                
                                self.update_sheet_cell(i, SHEET_COLUMNS['last_email_sent_date'], today)
                                
                                logger.info(f"Email sent to {row[SHEET_COLUMNS['company_name']]} ({reason})")
                                
                                # Delay between emails
                                time.sleep(EMAIL_DELAY_SECONDS)
                                
                            else:
                                errors += 1
                                
                        except Exception as e:
                            logger.error(f"Failed to process email for {row['Company Name']}: {e}")
                            errors += 1
                    
                    elif not should_send:
                        logger.info(f"Skipping {row['Company Name']}: {reason}")
                    
                    elif self.emails_sent_today >= MAX_DAILY_EMAILS:
                        logger.info(f"Daily email limit reached ({MAX_DAILY_EMAILS})")
                        break
                        
                except Exception as e:
                    logger.error(f"Error processing row {i+1}: {e}")
                    errors += 1
            
            logger.info(f"Email processing completed. Sent {emails_sent} emails, {errors} errors")
            return {'sent': emails_sent, 'errors': errors}
            
        except Exception as e:
            logger.error(f"Failed to process emails: {e}")
            return {'sent': 0, 'errors': 1}
    
    def run_automation(self) -> Dict[str, int]:
        """Run the complete automation process"""
        try:
            logger.info("🚀 Starting Gmail Automation")
            
            # Validate environment
            env_valid, missing_vars = validate_environment()
            if not env_valid:
                logger.error(f"Environment validation failed. Missing: {missing_vars}")
                return {'sent': 0, 'errors': 1}
            
            # Check resume setup
            available_resumes = list_available_resumes()
            found_resumes = sum(1 for info in available_resumes.values() if info['exists'])
            logger.info(f"Resume PDFs available: {found_resumes}/5")
            
            # Process emails
            results = self.process_emails()
            
            logger.info(f"✅ Automation completed successfully")
            return results
            
        except Exception as e:
            logger.error(f"❌ Automation failed: {e}")
            return {'sent': 0, 'errors': 1}

def main():
    """Main function to run the automation"""
    try:
        # Setup logging
        setup_logging('automation')
        
        # Create and run automation
        automation = GmailAutomation()
        results = automation.run_automation()
        
        print(f"Email processing completed. Sent {results['sent']} emails, {results['errors']} errors")
        
    except Exception as e:
        logger.error(f"Main automation failed: {e}")
        print(f"Automation failed: {e}")

if __name__ == "__main__":
    main() 