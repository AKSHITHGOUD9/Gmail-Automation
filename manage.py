#!/usr/bin/env python3
"""
Gmail Automation System - Management Script
Resume setup and system management utilities
"""

import sys
import os
from pathlib import Path

# Add src directory to path
sys.path.insert(0, str(Path(__file__).parent / 'src'))

from src.utils import (
    setup_logging, get_system_status, format_system_status,
    list_available_resumes, check_resume_setup, setup_resume_files,
    validate_environment
)

def show_help():
    """Show help information"""
    help_text = """
🔧 Gmail Automation Management

USAGE:
    python manage.py [command]

COMMANDS:
    status           Show system status
    resume-status    Check resume PDF status
    resume-setup     Show resume setup instructions
    validate         Validate environment configuration
    help             Show this help message

EXAMPLES:
    python manage.py status              # Show system status
    python manage.py resume-status       # Check resume PDFs
    python manage.py resume-setup        # Show setup instructions
    python manage.py validate            # Validate environment
    python manage.py help                # Show this help
    """
    print(help_text)

def show_resume_status():
    """Show resume PDF status"""
    try:
        print("📎 RESUME PDF STATUS:")
        print("=" * 50)
        
        available_resumes = list_available_resumes()
        found_count = 0
        
        for resume_type, info in available_resumes.items():
            status = "✅ AVAILABLE" if info['exists'] else "❌ MISSING"
            print(f"• {resume_type} ({info['name']}): {status}")
            if info['exists']:
                found_count += 1
        
        print(f"\n📊 SUMMARY: {found_count}/5 PDFs available")
        
        if found_count == 5:
            print("🎉 All resume PDFs are ready!")
        elif found_count > 0:
            print(f"⚠️  {5 - found_count} PDFs still needed")
        else:
            print("❌ No resume PDFs found. Please add your PDF files.")
            
    except Exception as e:
        print(f"❌ Failed to check resume status: {e}")

def show_resume_setup():
    """Show resume setup instructions"""
    try:
        instructions = setup_resume_files()
        print(instructions)
        
        # Also show current status
        print("\n" + "=" * 50)
        show_resume_status()
        
    except Exception as e:
        print(f"❌ Failed to show setup instructions: {e}")

def validate_environment_config():
    """Validate environment configuration"""
    try:
        print("🔧 VALIDATING ENVIRONMENT CONFIGURATION:")
        print("=" * 50)
        
        env_valid, missing_vars = validate_environment()
        
        if env_valid:
            print("✅ Environment: All variables configured")
        else:
            print("❌ Environment: Missing variables")
            for var in missing_vars:
                print(f"   • {var}")
        
        # Check resume status
        print("\n📎 Resume PDFs:")
        available_resumes = list_available_resumes()
        found_count = sum(1 for info in available_resumes.values() if info['exists'])
        print(f"   • {found_count}/5 PDFs available")
        
        # Overall status
        if env_valid and found_count == 5:
            print("\n🎉 System is fully configured and ready!")
        elif env_valid:
            print("\n⚠️  System is configured but missing resume PDFs")
        else:
            print("\n❌ System needs configuration")
            
    except Exception as e:
        print(f"❌ Failed to validate environment: {e}")

def main():
    """Main entry point"""
    if len(sys.argv) < 2:
        show_help()
        return
    
    command = sys.argv[1].lower()
    
    try:
        if command == 'status':
            setup_logging('manage')
            status = get_system_status()
            print(format_system_status(status))
            
        elif command == 'resume-status':
            show_resume_status()
            
        elif command == 'resume-setup':
            show_resume_setup()
            
        elif command == 'validate':
            validate_environment_config()
            
        elif command == 'help':
            show_help()
            
        else:
            print(f"❌ Unknown command: {command}")
            show_help()
            
    except KeyboardInterrupt:
        print("\n⏹️  Operation cancelled by user")
    except Exception as e:
        print(f"❌ Error: {e}")
        print("Use 'python manage.py help' for usage information")

if __name__ == "__main__":
    main() 