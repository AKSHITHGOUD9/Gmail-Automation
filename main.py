#!/usr/bin/env python3
"""
Gmail Automation System - Main Entry Point
Professional email automation with AI-powered personalization
"""

import sys
import os
from pathlib import Path

# Add src directory to path
sys.path.insert(0, str(Path(__file__).parent / 'src'))

from src.automation import main as run_automation
from src.reporting import main as run_reporting
from src.scheduler import main as run_scheduler
from src.utils import setup_logging, get_system_status, format_system_status

def show_help():
    """Show help information"""
    help_text = """
🚀 Gmail Automation System

USAGE:
    python main.py [command] [options]

COMMANDS:
    run              Run email automation manually
    report           Generate daily report
    report weekly    Generate weekly report
    scheduler        Start automated scheduler
    scheduler test   Test scheduler configuration
    status           Show system status
    help             Show this help message

EXAMPLES:
    python main.py run                    # Run email automation
    python main.py report                 # Generate daily report
    python main.py report weekly          # Generate weekly report
    python main.py scheduler              # Start automated scheduler
    python main.py scheduler test         # Test scheduler
    python main.py status                 # Show system status

FEATURES:
    ✅ AI-powered email personalization
    ✅ PDF resume attachments
    ✅ Notes integration
    ✅ Automated scheduling
    ✅ Daily and weekly reports
    ✅ Company research and scraping
    ✅ Multi-resume support (BA, CE, DE, DBI, FS)
    ✅ Follow-up automation
    ✅ Comprehensive logging
    """
    print(help_text)

def show_status():
    """Show system status"""
    try:
        setup_logging('main')
        status = get_system_status()
        print(format_system_status(status))
    except Exception as e:
        print(f"❌ Failed to get system status: {e}")

def main():
    """Main entry point"""
    if len(sys.argv) < 2:
        show_help()
        return
    
    command = sys.argv[1].lower()
    
    try:
        if command == 'run':
            print("🚀 Running email automation...")
            run_automation()
            
        elif command == 'report':
            report_type = sys.argv[2] if len(sys.argv) > 2 else 'daily'
            print(f"📊 Generating {report_type} report...")
            run_reporting()
            
        elif command == 'scheduler':
            test_mode = len(sys.argv) > 2 and sys.argv[2] == 'test'
            if test_mode:
                print("🧪 Testing scheduler configuration...")
            else:
                print("🤖 Starting automated scheduler...")
            run_scheduler()
            
        elif command == 'status':
            show_status()
            
        elif command == 'help':
            show_help()
            
        else:
            print(f"❌ Unknown command: {command}")
            show_help()
            
    except KeyboardInterrupt:
        print("\n⏹️  Operation cancelled by user")
    except Exception as e:
        print(f"❌ Error: {e}")
        print("Use 'python main.py help' for usage information")

if __name__ == "__main__":
    main() 