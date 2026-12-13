# EdTech Web Automation Project (HCL GUVI)

## Project Title
Automation Testing of HCL GUVI Application

## Objective
   Automate HCL GUVI Application [https://www.guvi.in] with Selenium + Pytest automation framework built using the **Page Object Model (POM)** design pattern to test UI functionalities, functional flow and Chat assistant.

---

## Project Overview

This project automates 10 functional test cases (**TC-1 to TC-10**) on the GUVI web application:
- Checking if the website loads properly and has the right page title
- Verifying Login and Sign-Up buttons and page navigation
- Validating navigation menu items (`Courses`, `LIVE Classes`, `Practice`)
- Checking if the Dobby Assistant chat widget appears on the homepage
- Testing Login (with valid and invalid credentials) and Logout flows

---

## Tools & Technologies Used

- **Python 3** — Programming language
- **Selenium WebDriver** — Browser automation (Chrome, Firefox, Edge, Safari)
- **Pytest** — Test runner and assertions
- **pytest-html** — Generates clean HTML test reports
- **Logging** — Saves step-by-step execution logs to a file

---

## Folder Structure


EdTech/
├── config/
│   ├── config.ini                 # Website URLs, default browser, and wait timeouts
│   └── test_data.json             # Expected titles/URLs, menu names, and login test data
├── pages/                         # Page Object Model (one class per web page)
│   ├── base_page.py               # Common Selenium methods (open, click, type, wait)
│   ├── home_page.py               # Homepage elements & actions
│   ├── login_page.py              # Login form elements & error message reader
│   ├── register_page.py           # Sign-Up page validation
│   └── dashboard_page.py          # Post-login profile menu, onboarding popup & logout
├── tests/
│   ├── conftest.py                # Opens/closes browser & takes screenshot if a test fails
│   ├── test_home_navigation.py    # Tests TC-1, TC-2, TC-3, TC-4, TC-5, TC-8, TC-9
│   └── test_authentication.py     # Tests TC-6, TC-7, TC-10
├── utilities/
│   ├── custom_logger.py           # Writes logs to logs/automation.log
│   └── read_properties.py         # Reads settings from config.ini and test_data.json
├── logs/
│   └── automation.log             # log file
├── reports/
│   └── test_report.html           #HTML test report
├── .gitignore
├── requirements.txt
└── README.md
```

---

## Test Cases Covered

| Test ID | What It Checks | Type |
| --- | --- | --- |
| **TC-1** | Opens `https://www.guvi.in` and checks the URL loads without error | Positive |
| **TC-2** | Verifies the homepage browser title matches the expected title | Positive |
| **TC-3** | Checks the **Login** button is visible, clickable, and opens `/sign-in/` | Positive |
| **TC-4** | Checks the **Sign up** button is visible, clickable, and opens `/register/` | Positive |
| **TC-5** | Verifies `/register/` loads properly with Name, Email, Password, and Mobile fields | Positive |
| **TC-6** | Logs in with valid credentials and verifies the user reaches the dashboard | Positive |
| **TC-7** | Tests wrong email/password, malformed email, and empty fields; verifies error message appears | Negative |
| **TC-8** | Checks `Courses`, `LIVE Classes`, and `Practice` menu items are visible and clickable | Positive |
| **TC-9** | Verifies the Dobby Assistant chat widget loads and is visible on the homepage | Positive |
| **TC-10** | Logs in, opens the user profile dropdown, clicks Sign Out, and verifies logout | Positive |


---

## Steps to Run


### Install Required Packages
``` bash
pip install -r requirements.txt
```

###  Set Login Credentials (test_data.json)

$env:GUVI_EMAIL="your-email@example.com"
$env:GUVI_PASSWORD="your-password"


## How to Run the Tests

### Run All Tests and Generate the HTML Report
```bash
pytest -v --html=reports/test_report.html --self-contained-html
```


---

## Viewing Logs, Reports & Screenshots

1. **HTML Test Report**: Open `reports/test_report.html` in any web browser (Chrome/Edge) to inspect pass/fail status, test duration, and logs.
2. **Execution Logs**: Open `logs/automation.log` to see detailed timestamped steps for every test case.
