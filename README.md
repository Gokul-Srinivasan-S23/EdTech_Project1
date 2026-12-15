# EdTech Automation Testing Framework

> Automated UI and functional testing framework for **HCL GUVI** ([https://www.guvi.in](https://www.guvi.in)) built with **Python**, **Selenium WebDriver**, and **Pytest** using the **Page Object Model (POM)**.

---

## Objective

Automate functional testing of the HCL GUVI web application by simulating user actions and validating:
- Homepage availability, title, and navigation flows
- Header menu visibility and Dobby Assistant chat widget presence
- Positive and negative login scenarios, onboarding modal handling, and logout

---

## Features

- **Functional Coverage**: URL & title checks, Login/Sign-Up buttons, menu items, Dobby Assistant widget, valid/invalid login, and logout.
- **Page Object Model (POM)**: Clean OOP design with a single locator property per element.
- **Cross-Browser Support**: Run tests on `chrome`, `firefox`, `edge`, or `safari` (with optional `--headless` mode).
- **Resilient Execution**: Explicit waits, exception handling, and automatic post-login onboarding popup handling.
- **Reporting & Logging**: Generates self-contained HTML reports (`pytest-html`) and execution logs (`reports/automation.log`).

---

## Project Structure

```text
EdTech/
├── pages/                             # Page Object classes (locators & actions)
│   ├── __init__.py
│   ├── base_page.py
│   ├── home_page.py
│   ├── login_page.py
│   └── dashboard_page.py
│
├── tests/                             # Pytest test suite (TC-1 to TC-10)
│   ├── __init__.py
│   ├── test_homepage.py
│   ├── test_login.py
│   └── test_logout.py
│
├── utils/                             # Config, WebDriver factory & logger
│   ├── __init__.py
│   ├── config.py
│   ├── driver_factory.py
│   └── logger.py
│
├── reports/                           # Test reports & execution logs
│   ├── automation.log
│   └── EdTech_Project1_test_report.html
│
├── conftest.py                        # Pytest fixture & CLI browser options
├── pytest.ini                         # Pytest discovery & default options
├── requirements.txt                   # Project dependencies
├── .gitignore
└── README.md
```

---

## Technologies Used

| Technology | Purpose |
| --- | --- |
| **Python 3** | Core programming language |
| **Selenium WebDriver** | Browser automation (via built-in Selenium Manager) |
| **Pytest** | Test runner and assertions |
| **Pytest-HTML** | Self-contained HTML test report generation |
| **Python Logging** | Step-by-step execution logging |
| **Git & GitHub** | Version control and repository hosting |

---

## Design Pattern

This project uses the **Page Object Model (POM)** design pattern:
- Each web page (`HomePage`, `LoginPage`, `DashboardPage`) has its own class inheriting common Selenium helpers from `BasePage`.
- Each UI element uses a single locator property, keeping test files clean, readable, and easy to maintain.

---

## Test Cases Covered

| # | Test Case | Description |
| --- | --- | --- |
| **1** | **URL Validation (`TC-1`)** | Opens `https://www.guvi.in` and verifies the page loads completely without errors. |
| **2** | **Page Title Validation (`TC-2`)** | Checks that the homepage browser title matches the expected title. |
| **3** | **Login Button Validation (`TC-3`)** | Confirms the **Login** button is visible, clickable, and navigates to `/sign-in`. |
| **4** | **Sign-Up Button Validation (`TC-4`)** | Confirms the **Sign up** button is visible, clickable, and navigates to `/register`. |
| **5** | **Sign-Up Page Navigation (`TC-5`)** | Verifies clicking **Sign up** redirects cleanly to `https://www.guvi.in/register`. |
| **6** | **Valid Login (`TC-6`)** | Logs in with valid credentials and verifies the user reaches the dashboard. |
| **7** | **Invalid Login (`TC-7`)** | Enters wrong credentials, confirms login fails, and checks the error message. |
| **8** | **Menu Validation (`TC-8`)** | Checks that `Courses`, `LIVE Classes`, and `Practice` menus are visible. |
| **9** | **Dobby Assistant Validation (`TC-9`)** | Verifies the Dobby Assistant chat widget is displayed on the homepage. |
| **10** | **Logout Validation (`TC-10`)** | Logs in, opens the profile menu, clicks **Sign Out**, and confirms logout. |

---

## How to Run

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Set Valid Credentials *(Required for TC-6 & TC-10)*

Set your GUVI credentials in PowerShell before running tests:

```powershell
$env:GUVI_EMAIL="your-email@example.com"
$env:GUVI_PASSWORD="your-password"
```

### 3. Run the Tests

Run the full suite (defaults to Chrome):

```bash
pytest
```

Run with a specific browser or headless mode:

```bash
pytest --browser=edge
pytest --browser=chrome --headless=true
```

### 4. Generate HTML Report

```bash
pytest --html=reports/EdTech_Project1_test_report.html --self-contained-html
```

---

## Test Report & Logs

- **HTML Report**: Open `reports/EdTech_Project1_test_report.html` in any browser to view pass/fail results and share via Google Drive.
- **Execution Logs**: Open `reports/automation.log` to review timestamped steps for every test run.
