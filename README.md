# 🚀 Gmail Automation System

Professional email automation with AI-powered personalization, PDF resume attachments, and comprehensive reporting.

## ✨ Features

- **🤖 AI-Powered Personalization**: GPT-4 integration for personalized email generation
- **📎 PDF Resume Attachments**: Automatic attachment of relevant resume PDFs
- **📝 Notes Integration**: Incorporate custom notes into email content
- **🔄 Automated Scheduling**: Multiple daily sessions with smart follow-up system
- **📊 Comprehensive Reporting**: Daily and weekly analytics reports
- **🌐 Company Research**: Automatic website scraping for context
- **📋 Multi-Resume Support**: BA, CE, DE, DBI, FS resume types
- **📈 Performance Tracking**: Detailed analytics and metrics
- **🔧 Professional Architecture**: Modular, maintainable codebase

## 🏗️ Architecture

```
Gmail Automation/
├── src/                    # Core source code
│   ├── __init__.py        # Package initialization
│   ├── config.py          # Configuration settings
│   ├── data.py            # Resume content & training data
│   ├── utils.py           # Utility functions
│   ├── automation.py      # Main automation engine
│   ├── reporting.py       # Reporting system
│   └── scheduler.py       # Automated scheduler
├── resumes/               # PDF resume files
├── logs/                  # System logs
├── main.py               # Main entry point
├── manage.py             # Management utilities
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## 🚀 Quick Start

### 1. Installation

```bash
# Clone the repository
git clone <repository-url>
cd Gmail-Automation

# Install dependencies
pip install -r requirements.txt
```

### 2. Configuration

Create a `.env` file with your credentials:

```env
# Google Sheets
SHEET_NAME=Gmail Automation Tracker
CREDENTIALS_FILE=credentials.json

# OpenAI
OPENAI_API_KEY=your_openai_api_key

# Gmail
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_app_password
```

### 3. Setup Resume PDFs

```bash
# Check resume status
python manage.py resume-status

# Get setup instructions
python manage.py resume-setup
```

Add your PDF resumes to the `resumes/` folder:
- `BA_Business_Analyst_Resume.pdf`
- `CE_Cloud_Engineer_Resume.pdf`
- `DE_Data_Engineer_Resume.pdf`
- `DBI_Data_BI_Analyst_Resume.pdf`
- `FS_Full_Stack_Software_Engineer_Resume.pdf`

### 4. Validate System

```bash
# Check system status
python manage.py status

# Validate configuration
python manage.py validate
```

## 📖 Usage

### Manual Operations

```bash
# Run email automation
python main.py run

# Generate daily report
python main.py report

# Generate weekly report
python main.py report weekly

# Check system status
python main.py status
```

### Automated Scheduling

```bash
# Start automated scheduler
python main.py scheduler

# Test scheduler configuration
python main.py scheduler test
```

### Management Commands

```bash
# Check resume status
python manage.py resume-status

# Get setup instructions
python manage.py resume-setup

# Validate environment
python manage.py validate
```

## 📊 Google Sheet Structure

Your Google Sheet should have these columns:

| Column | Description | Example |
|--------|-------------|---------|
| Company Name | Company name | "TechCorp Inc" |
| Website | Company website | "https://techcorp.com" |
| Contact Email | Recipient email | "hr@techcorp.com" |
| Resume Type | Resume type to use | "FS" (Full Stack) |
| Notes | Custom notes | "Hiring React developers" |
| Initial Email Sent Date | Date of first email | "2025-08-05" |
| Last Email Sent Date | Date of last email | "2025-08-05" |
| Email Sent | Whether email sent | "Y" or "N" |
| Follow-up Count | Number of follow-ups | "0", "1", "2" |
| Replied | Whether replied | "Y" or "N" |

## ⏰ Automated Schedule

- **9:00 AM** - Morning email session
- **2:00 PM** - Afternoon email session
- **4:00 PM** - Late afternoon email session
- **8:00 PM** - Daily report generation
- **Sunday 6:00 PM** - Weekly summary

## 📈 Features in Detail

### 🤖 AI-Powered Personalization

- **Company Research**: Automatically scrapes company websites for context
- **Resume Alignment**: Uses your actual resume content for personalization
- **Training Examples**: Learns from successful email patterns
- **Notes Integration**: Incorporates your custom notes naturally

### 📎 PDF Resume Attachments

- **Automatic Selection**: Attaches the correct resume based on resume type
- **Professional Formatting**: Clean PDF attachments with proper naming
- **Status Monitoring**: Tracks which PDFs are available

### 📝 Notes Integration

Add custom notes to any company row:

```
Notes: "They're hiring for React developers, mention my React experience"
```

GPT will naturally incorporate these notes into the email content.

### 🔄 Follow-up Automation

- **Smart Timing**: 4, 8, 12-day follow-up intervals
- **Status Tracking**: Monitors reply status and follow-up count
- **Automatic Updates**: Updates Google Sheet with progress

### 📊 Comprehensive Reporting

**Daily Reports Include:**
- Total companies and emails sent
- Breakdown by resume type and status
- Performance metrics (reply rate, engagement)
- Recent activity and next steps
- Resume PDF status

**Weekly Reports Include:**
- Weekly performance trends
- Reply rate analysis
- Goals for next week
- System health status

## 🔧 Configuration

### Environment Variables

```env
# Required
OPENAI_API_KEY=your_openai_api_key
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_app_password
SHEET_NAME=your_sheet_name
CREDENTIALS_FILE=credentials.json

# Optional (with defaults)
GPT_MODEL=gpt-3.5-turbo
MAX_DAILY_EMAILS=15
EMAIL_DELAY_SECONDS=2
```

### Customizing Schedule

Edit `src/config.py`:

```python
# Email automation times
EMAIL_SESSIONS = [
    ("09:00", "Morning"),
    ("14:00", "Afternoon"),
    ("16:00", "Late Afternoon")
]

# Report times
DAILY_REPORT_TIME = "20:00"  # 8 PM
WEEKLY_SUMMARY_TIME = "18:00"  # 6 PM (Sundays)
```

## 📋 Resume Types

| Type | Description | Use Case |
|------|-------------|----------|
| BA | Business Analyst | Business analysis, data analysis roles |
| CE | Cloud Engineer | Cloud infrastructure, DevOps roles |
| DE | Data Engineer | Data engineering, ETL pipeline roles |
| DBI | Data/BI Analyst | Data analysis, business intelligence roles |
| FS | Full Stack | Full-stack development, software engineering roles |

## 🚨 Troubleshooting

### Common Issues

1. **"Environment validation failed"**
   - Check your `.env` file
   - Verify all required variables are set
   - Run `python manage.py validate`

2. **"Resume PDF not found"**
   - Add PDF files to `resumes/` folder
   - Use exact filenames (e.g., `BA_Business_Analyst_Resume.pdf`)
   - Run `python manage.py resume-status`

3. **"Google Sheets connection failed"**
   - Check `credentials.json` file exists
   - Verify Google Service Account setup
   - Ensure sheet is shared with service account

4. **"Gmail authentication failed"**
   - Enable 2-Factor Authentication
   - Generate App Password
   - Use App Password in `.env` file

### Debug Mode

```bash
# Enable debug logging
export LOG_LEVEL=DEBUG
python main.py run
```

## 📊 Performance Metrics

The system tracks:
- **Reply Rate**: Percentage of companies that replied
- **Follow-up Rate**: Percentage ready for follow-up
- **Engagement Rate**: Overall engagement metrics
- **Email Volume**: Daily/weekly email counts
- **Resume Usage**: Which resume types are most effective

## 🔒 Security

- **Environment Variables**: Sensitive data stored in `.env`
- **App Passwords**: Gmail authentication via app passwords
- **Service Accounts**: Google Sheets access via service accounts
- **Logging**: Comprehensive logging for monitoring
- **Error Handling**: Robust error handling and recovery

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License.

## 🆘 Support

For issues and questions:
1. Check the troubleshooting section
2. Review the logs in `logs/` directory
3. Run `python manage.py validate` for system check
4. Create an issue with detailed error information

---

**🎉 Ready to automate your email outreach with AI-powered personalization!** 