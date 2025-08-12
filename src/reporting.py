"""
Reporting System for Gmail Automation
Generates comprehensive daily and weekly reports
"""

import gspread
import logging
from datetime import datetime, timedelta
from oauth2client.service_account import ServiceAccountCredentials
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import smtplib
from typing import Dict, List, Optional, Tuple

from .config import *
from .data import *
from .utils import *

logger = logging.getLogger(__name__)

class ReportingSystem:
    """Comprehensive reporting system for email automation"""
    
    def __init__(self):
        """Initialize the reporting system"""
        self.setup_google_sheets()
        self.setup_gmail()
    
    def setup_google_sheets(self):
        """Initialize Google Sheets connection"""
        try:
            creds = ServiceAccountCredentials.from_json_keyfile_name(CREDENTIALS_FILE, SCOPES)
            self.client = gspread.authorize(creds)
            self.sheet = self.client.open(SHEET_NAME).sheet1
            logger.info("Google Sheets connection established for reporting")
        except Exception as e:
            logger.error(f"Failed to connect to Google Sheets: {e}")
            raise
    
    def setup_gmail(self):
        """Test Gmail connection"""
        try:
            with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
                server.starttls()
                server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            logger.info("Gmail connection established for reporting")
        except Exception as e:
            logger.error(f"Failed to connect to Gmail: {e}")
            raise
    
    def get_sheet_data(self) -> List[Dict]:
        """Get all data from Google Sheet"""
        try:
            return self.sheet.get_all_records()
        except Exception as e:
            logger.error(f"Failed to get sheet data: {e}")
            return []
    
    def analyze_sheet_data(self) -> Dict[str, any]:
        """Analyze sheet data for reporting"""
        try:
            rows = self.get_sheet_data()
            today = datetime.now().date()
            
            # Initialize counters
            analysis = {
                'total_companies': len(rows),
                'emails_sent_today': 0,
                'initial_emails_sent': 0,
                'follow_up_emails_sent': 0,
                'replies_received': 0,
                'pending_follow_ups': 0,
                'companies_by_resume_type': {},
                'companies_by_status': {},
                'recent_activity': [],
                'performance_metrics': {}
            }
            
            # Analyze each row
            for row in rows:
                from .config import SHEET_COLUMNS
                
                company_name = row.get(SHEET_COLUMNS['company_name'], 'Unknown')
                resume_type = row.get(SHEET_COLUMNS['resume_type'], 'Unknown')
                email_sent = row.get(SHEET_COLUMNS['email_sent'], '')
                last_email_sent = row.get(SHEET_COLUMNS['last_email_sent_date'], '')
                follow_up_count = int(row.get(SHEET_COLUMNS['follow_up_count'], 0) or 0)
                replied = row.get(SHEET_COLUMNS['replied'], 'N')
                
                # Count by resume type
                if resume_type not in analysis['companies_by_resume_type']:
                    analysis['companies_by_resume_type'][resume_type] = 0
                analysis['companies_by_resume_type'][resume_type] += 1
                
                # Check emails sent today
                if last_email_sent:
                    try:
                        last_date = datetime.strptime(last_email_sent, '%Y-%m-%d').date()
                        if last_date == today:
                            analysis['emails_sent_today'] += 1
                            if email_sent == 'Y' and follow_up_count == 0:
                                analysis['initial_emails_sent'] += 1
                            else:
                                analysis['follow_up_emails_sent'] += 1
                            
                            # Add to recent activity
                            analysis['recent_activity'].append({
                                'company': company_name,
                                'type': 'initial' if email_sent == 'Y' and follow_up_count == 0 else 'follow_up',
                                'resume_type': resume_type
                            })
                    except:
                        pass
                
                # Count replies
                if replied == 'Y':
                    analysis['replies_received'] += 1
                
                # Count pending follow-ups
                if email_sent == 'Y' and replied == 'N' and follow_up_count < 3:
                    analysis['pending_follow_ups'] += 1
                
                # Categorize by status
                if replied == 'Y':
                    status = 'Replied'
                elif email_sent == 'Y':
                    status = 'Follow-up Pending'
                else:
                    status = 'Not Started'
                
                if status not in analysis['companies_by_status']:
                    analysis['companies_by_status'][status] = 0
                analysis['companies_by_status'][status] += 1
            
            # Calculate performance metrics
            if analysis['total_companies'] > 0:
                analysis['performance_metrics'] = {
                    'reply_rate': round((analysis['replies_received'] / analysis['total_companies']) * 100, 1),
                    'follow_up_rate': round((analysis['pending_follow_ups'] / analysis['total_companies']) * 100, 1),
                    'engagement_rate': round(((analysis['replies_received'] + analysis['pending_follow_ups']) / analysis['total_companies']) * 100, 1)
                }
            
            return analysis
            
        except Exception as e:
            logger.error(f"Failed to analyze sheet data: {e}")
            return {}
    
    def generate_daily_report(self) -> Optional[str]:
        """Generate comprehensive daily report"""
        try:
            analysis = self.analyze_sheet_data()
            
            if not analysis:
                return None
            
            # Get resume status
            available_resumes = list_available_resumes()
            found_resumes = sum(1 for info in available_resumes.values() if info['exists'])
            
            # Format report
            report = f"""
📊 Daily Email Automation Report - {datetime.now().strftime('%B %d, %Y')}
{'='*60}

📈 SUMMARY:
• Total Companies: {analysis['total_companies']}
• Emails Sent Today: {analysis['emails_sent_today']}
• Initial Emails: {analysis['initial_emails_sent']}
• Follow-up Emails: {analysis['follow_up_emails_sent']}
• Replies Received: {analysis['replies_received']}
• Pending Follow-ups: {analysis['pending_follow_ups']}

📋 BREAKDOWN BY RESUME TYPE:
"""
            
            for resume_type, count in analysis['companies_by_resume_type'].items():
                report += f"• {resume_type}: {count} companies\n"
            
            report += f"""
📊 STATUS BREAKDOWN:
"""
            
            for status, count in analysis['companies_by_status'].items():
                report += f"• {status}: {count} companies\n"
            
            # Add performance metrics
            if analysis['performance_metrics']:
                report += f"""
📈 PERFORMANCE METRICS:
• Reply Rate: {analysis['performance_metrics']['reply_rate']}%
• Follow-up Rate: {analysis['performance_metrics']['follow_up_rate']}%
• Engagement Rate: {analysis['performance_metrics']['engagement_rate']}%
"""
            
            # Add recent activity
            if analysis['recent_activity']:
                report += f"""
🎯 RECENT ACTIVITY (Today):
"""
                for activity in analysis['recent_activity'][:5]:  # Show last 5
                    report += f"• {activity['company']} ({activity['type']} - {activity['resume_type']})\n"
            
            report += f"""
📎 RESUME PDF STATUS:
• PDFs Available: {found_resumes}/5
"""
            
            for resume_type, info in available_resumes.items():
                status = "✅" if info['exists'] else "❌"
                report += f"• {resume_type}: {status}\n"
            
            report += f"""
🎯 NEXT STEPS:
• Companies ready for follow-up: {analysis['pending_follow_ups']}
• New companies to add: Consider adding more companies
• Resume updates needed: {5 - found_resumes} PDFs missing

📅 Report generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""
            
            return report
            
        except Exception as e:
            logger.error(f"Failed to generate daily report: {e}")
            return None
    
    def generate_weekly_report(self) -> Optional[str]:
        """Generate comprehensive weekly report"""
        try:
            analysis = self.analyze_sheet_data()
            end_date = datetime.now()
            start_date = end_date - timedelta(days=7)
            
            if not analysis:
                return None
            
            # Get resume status
            available_resumes = list_available_resumes()
            found_resumes = sum(1 for info in available_resumes.values() if info['exists'])
            
            # Calculate weekly metrics
            weekly_emails = analysis['emails_sent_today'] * 7  # Estimate
            weekly_replies = analysis['replies_received']  # Total replies
            
            report = f"""
📊 Weekly Email Automation Summary - {end_date.strftime('%B %d, %Y')}
{'='*60}

📅 Period: {start_date.strftime('%B %d')} - {end_date.strftime('%B %d, %Y')}

🎯 WEEKLY ACTIVITY:
• Email automation sessions: 21 (3 per day x 7 days)
• Daily reports generated: 7
• Total emails sent: ~{weekly_emails}
• Total replies received: {weekly_replies}

📈 PERFORMANCE METRICS:
• Average emails per day: ~{analysis['emails_sent_today']}
• Reply rate: {analysis['performance_metrics'].get('reply_rate', 0)}%
• Follow-up completion rate: {analysis['performance_metrics'].get('follow_up_rate', 0)}%

📋 BREAKDOWN BY RESUME TYPE:
"""
            
            for resume_type, count in analysis['companies_by_resume_type'].items():
                report += f"• {resume_type}: {count} companies\n"
            
            report += f"""
📊 STATUS BREAKDOWN:
"""
            
            for status, count in analysis['companies_by_status'].items():
                report += f"• {status}: {count} companies\n"
            
            report += f"""
📎 RESUME PDF STATUS:
• PDFs Available: {found_resumes}/5
"""
            
            for resume_type, info in available_resumes.items():
                status = "✅" if info['exists'] else "❌"
                report += f"• {resume_type}: {status}\n"
            
            report += f"""
🎯 NEXT WEEK GOALS:
• Companies ready for follow-up: {analysis['pending_follow_ups']}
• New companies to add: Consider adding more companies
• Resume updates needed: {5 - found_resumes} PDFs missing
• Monitor reply rates and adjust strategy

📅 Summary generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""
            
            return report
            
        except Exception as e:
            logger.error(f"Failed to generate weekly report: {e}")
            return None
    
    def send_report(self, report: str, report_type: str = 'daily') -> bool:
        """Send report via email"""
        try:
            message = MIMEMultipart()
            message['From'] = EMAIL_ADDRESS
            message['To'] = EMAIL_ADDRESS  # Send to yourself
            message['Subject'] = f"{report_type.title()} Email Automation Report - {datetime.now().strftime('%B %d, %Y')}"
            
            message.attach(MIMEText(report, 'plain'))
            
            with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
                server.starttls()
                server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
                server.sendmail(EMAIL_ADDRESS, EMAIL_ADDRESS, message.as_string())
            
            logger.info(f"{report_type.title()} report sent successfully")
            return True
            
        except Exception as e:
            logger.error(f"Failed to send {report_type} report: {e}")
            return False
    
    def run_daily_report(self) -> bool:
        """Run the complete daily report process"""
        try:
            logger.info("Generating daily report...")
            report = self.generate_daily_report()
            
            if report:
                print(report)  # Print to console
                
                # Send via email
                if self.send_report(report, 'daily'):
                    logger.info("Daily report completed successfully")
                    return True
                else:
                    logger.error("Failed to send daily report")
                    return False
            else:
                logger.error("Failed to generate daily report")
                return False
                
        except Exception as e:
            logger.error(f"Daily report process failed: {e}")
            return False
    
    def run_weekly_report(self) -> bool:
        """Run the complete weekly report process"""
        try:
            logger.info("Generating weekly report...")
            report = self.generate_weekly_report()
            
            if report:
                print(report)  # Print to console
                
                # Send via email
                if self.send_report(report, 'weekly'):
                    logger.info("Weekly report completed successfully")
                    return True
                else:
                    logger.error("Failed to send weekly report")
                    return False
            else:
                logger.error("Failed to generate weekly report")
                return False
                
        except Exception as e:
            logger.error(f"Weekly report process failed: {e}")
            return False

def main():
    """Main function to run reporting"""
    try:
        # Setup logging
        setup_logging('reports')
        
        # Create and run reporting system
        reporting = ReportingSystem()
        
        # Check command line arguments for report type
        import sys
        report_type = sys.argv[1] if len(sys.argv) > 1 else 'daily'
        
        if report_type == 'weekly':
            success = reporting.run_weekly_report()
        else:
            success = reporting.run_daily_report()
        
        if success:
            print("✅ Report completed successfully")
        else:
            print("❌ Report failed")
            
    except Exception as e:
        logger.error(f"Reporting failed: {e}")
        print(f"Reporting failed: {e}")

if __name__ == "__main__":
    main() 