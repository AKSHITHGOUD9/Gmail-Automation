#!/usr/bin/env python3
"""
Automated Scheduler for Gmail Automation
Runs email automation and reporting at scheduled times
"""

import schedule
import time
import logging
from datetime import datetime, timedelta
from typing import Dict, List, Optional

from .config import *
from .utils import setup_logging
from .automation import GmailAutomation
from .reporting import ReportingSystem

logger = logging.getLogger(__name__)

class AutomatedScheduler:
    """Automated scheduler for email automation and reporting"""
    
    def __init__(self):
        """Initialize the automated scheduler"""
        self.automation = None
        self.reporting = None
        self.setup_schedule()
        self.session_stats = {}
    
    def setup_schedule(self):
        """Setup the automated schedule"""
        
        # Email automation runs
        for time_str, session_name in EMAIL_SESSIONS:
            schedule.every().day.at(time_str).do(
                self.run_email_automation, session_name
            )
        
        # Daily report at specified time
        schedule.every().day.at(DAILY_REPORT_TIME).do(self.run_daily_report)
        
        # Weekly summary on Sundays
        schedule.every().sunday.at(WEEKLY_SUMMARY_TIME).do(self.run_weekly_report)
        
        logger.info("Automated schedule set up successfully")
        logger.info(f"Email automation: {', '.join([f'{time} ({name})' for time, name in EMAIL_SESSIONS])}")
        logger.info(f"Daily report: {DAILY_REPORT_TIME}")
        logger.info(f"Weekly summary: Sunday {WEEKLY_SUMMARY_TIME}")
    
    def initialize_services(self):
        """Initialize automation and reporting services"""
        try:
            if not self.automation:
                self.automation = GmailAutomation()
            if not self.reporting:
                self.reporting = ReportingSystem()
            logger.info("Services initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize services: {e}")
            raise
    
    def run_email_automation(self, session_name: str):
        """Run email automation with session tracking"""
        try:
            logger.info(f"Starting {session_name} email automation session...")
            start_time = datetime.now()
            
            # Initialize services if needed
            self.initialize_services()
            
            # Run the email automation
            results = self.automation.run_automation()
            
            end_time = datetime.now()
            duration = end_time - start_time
            
            # Store session stats
            self.session_stats[session_name] = {
                'timestamp': start_time.isoformat(),
                'duration': str(duration),
                'emails_sent': results.get('sent', 0),
                'errors': results.get('errors', 0)
            }
            
            logger.info(f"{session_name} email automation completed in {duration}")
            logger.info(f"Results: {results['sent']} emails sent, {results['errors']} errors")
            
        except Exception as e:
            logger.error(f"{session_name} email automation failed: {e}")
    
    def run_daily_report(self):
        """Run daily report and send it"""
        try:
            logger.info("Starting daily report generation...")
            
            # Initialize services if needed
            self.initialize_services()
            
            success = self.reporting.run_daily_report()
            
            if success:
                logger.info("Daily report completed successfully")
            else:
                logger.error("Daily report failed")
            
        except Exception as e:
            logger.error(f"Daily report failed: {e}")
    
    def run_weekly_report(self):
        """Run weekly summary report"""
        try:
            logger.info("Starting weekly summary...")
            
            # Initialize services if needed
            self.initialize_services()
            
            success = self.reporting.run_weekly_report()
            
            if success:
                logger.info("Weekly summary completed successfully")
            else:
                logger.error("Weekly summary failed")
            
        except Exception as e:
            logger.error(f"Weekly summary failed: {e}")
    
    def get_scheduler_status(self) -> Dict[str, any]:
        """Get current scheduler status"""
        status = {
            'running': True,
            'timestamp': datetime.now().isoformat(),
            'next_jobs': [],
            'session_stats': self.session_stats,
            'schedule_info': {
                'email_sessions': EMAIL_SESSIONS,
                'daily_report_time': DAILY_REPORT_TIME,
                'weekly_report_time': WEEKLY_SUMMARY_TIME
            }
        }
        
        # Get next scheduled jobs
        for job in schedule.jobs:
            status['next_jobs'].append({
                'function': job.job_func.__name__,
                'next_run': job.next_run.isoformat() if job.next_run else None,
                'interval': str(job.interval) if hasattr(job, 'interval') else 'daily'
            })
        
        return status
    
    def format_scheduler_status(self, status: Dict[str, any]) -> str:
        """Format scheduler status for display"""
        report = f"🤖 SCHEDULER STATUS - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
        report += "=" * 60 + "\n\n"
        
        # Schedule information
        report += "📅 SCHEDULE:\n"
        for time_str, session_name in EMAIL_SESSIONS:
            report += f"• {time_str} - {session_name} Email Session\n"
        report += f"• {DAILY_REPORT_TIME} - Daily Report\n"
        report += f"• Sunday {WEEKLY_SUMMARY_TIME} - Weekly Summary\n\n"
        
        # Next jobs
        if status['next_jobs']:
            report += "⏰ NEXT SCHEDULED JOBS:\n"
            for job in status['next_jobs'][:5]:  # Show next 5
                report += f"• {job['function']} - {job['next_run']}\n"
        else:
            report += "⏰ No upcoming jobs scheduled\n"
        
        # Session statistics
        if status['session_stats']:
            report += "\n📊 RECENT SESSION STATS:\n"
            for session, stats in list(status['session_stats'].items())[-3:]:  # Last 3
                report += f"• {session}: {stats['emails_sent']} emails, {stats['errors']} errors\n"
        
        return report
    
    def run(self):
        """Run the automated scheduler"""
        logger.info("🚀 Starting Automated Email Automation Scheduler")
        logger.info("Press Ctrl+C to stop the scheduler")
        
        try:
            while True:
                schedule.run_pending()
                time.sleep(60)  # Check every minute
                
        except KeyboardInterrupt:
            logger.info("Scheduler stopped by user")
            self.shutdown()
        except Exception as e:
            logger.error(f"Scheduler failed: {e}")
            self.shutdown()
    
    def shutdown(self):
        """Graceful shutdown of the scheduler"""
        logger.info("Shutting down scheduler...")
        
        # Print final status
        status = self.get_scheduler_status()
        print(self.format_scheduler_status(status))
        
        logger.info("Scheduler shutdown complete")
    
    def test_scheduler(self):
        """Test the scheduler without running continuously"""
        logger.info("🧪 Testing scheduler configuration...")
        
        # Print schedule information
        status = self.get_scheduler_status()
        print(self.format_scheduler_status(status))
        
        # Test service initialization
        try:
            self.initialize_services()
            logger.info("✅ Service initialization test passed")
        except Exception as e:
            logger.error(f"❌ Service initialization test failed: {e}")
            return False
        
        logger.info("✅ Scheduler test completed successfully")
        return True

def main():
    """Main function to run the automated scheduler"""
    try:
        # Setup logging
        setup_logging('scheduler')
        
        # Create scheduler
        scheduler = AutomatedScheduler()
        
        # Check for test mode
        import sys
        if len(sys.argv) > 1 and sys.argv[1] == 'test':
            scheduler.test_scheduler()
        else:
            scheduler.run()
            
    except Exception as e:
        logger.error(f"Automated scheduler failed: {e}")
        print(f"Scheduler failed: {e}")

if __name__ == "__main__":
    main() 