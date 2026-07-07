# LinkedIn Job Finder Bot

An automated job discovery and notification system built using Python and Playwright that searches LinkedIn jobs, extracts relevant job information, generates structured reports, and sends email notifications.

---

## Project Overview

Finding suitable job opportunities manually requires significant time and repetitive effort. This project automates the job discovery workflow by interacting with LinkedIn through browser automation.

The LinkedIn Job Finder Bot performs automated job searches based on user-defined keywords, extracts job details, stores results in CSV format, and sends completion notifications through email.

The project demonstrates practical implementation of:

* Web automation
* Secure environment configuration
* Data extraction
* File processing
* Email automation
* Application logging
* Modular Python architecture

---

# Features

## 1. Secure Configuration Management

Implemented using:

* `python-dotenv`
* Environment variables
* Configuration validation

Sensitive information is stored securely outside the source code.

Supported configurations:

* LinkedIn credentials
* Gmail credentials
* Search keyword
* Resume path

---

## 2. LinkedIn Login Automation

Implemented using:

* Playwright browser automation

Capabilities:

* Automated browser launch
* LinkedIn authentication
* Session handling
* Login verification

Note:

This project does not attempt CAPTCHA bypass or MFA bypass. Human verification steps are handled manually when required.

---

## 3. Automated Job Search

The bot automatically:

* Opens LinkedIn Jobs
* Searches using configured keywords
* Loads available job listings

Example search keyword:

```
Java Developer Contract
```

---

## 4. Job Information Extraction

The system extracts important job information:

* Job title
* Job URL

Extracted results are displayed and processed automatically.

---

## 5. CSV Report Generation

Using Pandas, extracted job information is converted into a structured CSV file.

Generated output:

```
jobs.csv
```

Example data:

| Job Title         | Job URL          |
| ----------------- | ---------------- |
| Software Engineer | LinkedIn Job URL |

---

## 6. Email Notification System

Integrated using:

* Gmail SMTP
* Gmail App Password authentication

The system sends an email notification containing:

* Project execution status
* Search keyword used
* Generated report information
* Resume reference path

---

## 7. Application Logging

A professional logging system tracks:

* Configuration loading
* Browser execution
* Login status
* Job searching
* Extraction process
* CSV generation
* Email delivery

Log location:

```
logs/app.log
```

---

# Technology Stack

| Technology     | Purpose                            |
| -------------- | ---------------------------------- |
| Python 3.14    | Core programming language          |
| Playwright     | Browser automation                 |
| Pandas         | Data processing and CSV generation |
| python-dotenv  | Secure configuration management    |
| Gmail SMTP     | Email notification service         |
| Logging Module | Application monitoring             |
| Cursor IDE     | Development environment            |
| Windows 11     | Operating environment              |

---

# System Architecture

```
                 User Configuration
                       |
                       |
                    .env File
                       |
                       |
                 Python Application
                       |
        --------------------------------
        |              |               |
        |              |               |
 LinkedIn Bot    Data Processing   Email Service
        |              |               |
        |              |               |
 Job Search     CSV Generation    Gmail SMTP
        |
        |
 Job Information Extraction
        |
        |
    Execution Logs
```

---

# Project Structure

```
linkedin-job-finder-bot/

│
├── main.py
├── linkedin.py
├── gmail.py
├── config.py
├── utils.py
│
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
│
└── screenshots/
    ├── 01_project_folder_and_venv.png
    ├── 02_venv_activated.png
    ├── 03_playwright_installed.png
    ├── 04_project_structure_created.png
    ├── 05_configuration_browser_test.png
    ├── 06_linkedin_login_success.png
    ├── 07_job_search_results.png
    ├── 08_job_extraction_terminal_output.png
    ├── 09_csv_generated.png
    ├── 10_email_sent_successfully.png
    ├── 11_logs_generated.png
    └── 12_complete_workflow_success.png
```

---

# Installation and Setup

## 1. Clone Repository

```bash
git clone <repository-url>
```

Navigate into the project:

```bash
cd linkedin-job-finder-bot
```

---

## 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate environment:

Windows:

```bash
venv\Scripts\activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Install Playwright Browser

```bash
playwright install
```

---

# Environment Configuration

Create a `.env` file using `.env.example`.

Example:

```env
LINKEDIN_EMAIL=your_email
LINKEDIN_PASSWORD=your_password

GMAIL_EMAIL=your_email
GMAIL_APP_PASSWORD=your_app_password

SEARCH_KEYWORD=Java Developer Contract

RESUME_PATH=resume/resume.pdf
```

Never upload `.env` to GitHub.

---

# Running the Application

Execute:

```bash
python main.py
```

Workflow:

1. Load configuration
2. Launch browser
3. Login to LinkedIn
4. Search jobs
5. Extract job information
6. Generate CSV report
7. Send email notification
8. Save execution logs

---

# Screenshots

## Complete Workflow Execution

Screenshots demonstrating implementation:

### Project Setup

![Project Setup](screenshots/01_project_folder_and_venv.png)

### LinkedIn Login Success

![Login Success](screenshots/06_linkedin_login_success.png)

### Job Search Results

![Job Search](screenshots/07_job_search_results.png)

### Job Extraction

![Extraction](screenshots/08_job_extraction_terminal_output.png)

### CSV Generation

![CSV Generation](screenshots/09_csv_generated.png)

### Email Notification

![Email Sent](screenshots/10_email_sent_successfully.png)

### Complete Workflow

![Complete Workflow](screenshots/12_complete_workflow_success.png)

---

# Engineering Decisions

## Why Playwright?

Playwright provides reliable browser automation with modern web application support.

## Why Environment Variables?

Credentials and sensitive information are separated from application code.

## Why No Automatic Job Application?

Automatic job submission introduces reliability and compliance issues due to:

* Dynamic website changes
* CAPTCHA challenges
* Authentication restrictions

This project focuses on reliable job discovery automation.

---

# Future Enhancements

Possible improvements:

* Multi-keyword job searching
* Database integration
* Web dashboard
* Scheduled automated execution
* Job filtering based on experience and skills
* Analytics dashboard
* Cloud deployment

---

# Project Status

Current Status:

Completed

Implemented:

* LinkedIn automation
* Job extraction
* CSV reporting
* Email notification
* Logging system
* Secure configuration handling

---

# Author

**Dharshini R**

Python Automation Project

---

# References

* Python Documentation
  https://www.python.org/

* Playwright Documentation
  https://playwright.dev/

* Pandas Documentation
  https://pandas.pydata.org/

