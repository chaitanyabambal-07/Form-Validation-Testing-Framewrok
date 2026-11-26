# Form Validation Testing Framework

This is a beginner-friendly, Page Object Model (POM) based Selenium automation testing project in Python. It is designed to be simple, clean, and interview-ready.

## Target Website
The framework automates the [DemoQA Automation Practice Form](https://demoqa.com/automation-practice-form).

## Framework Structure

The framework is built using the **Page Object Model (POM)** design pattern, separating the UI element locators and behaviors from the actual test scripts.

```text
Form Validation Testing Framework/
├── pages/
│   ├── base_page.py             # Reusable Selenium methods (click, send_keys, explicit waits)
│   └── practice_form_page.py    # Locators and methods specific to the DemoQA Form
├── tests/
│   └── test_practice_form.py    # Pytest test cases validating different scenarios
├── utils/
│   └── locators.py              # Centralized web element locators
├── conftest.py                  # Pytest fixtures for driver setup and teardown
├── pytest.ini                   # Pytest configurations
├── requirements.txt             # Project dependencies
└── README.md                    # Project documentation
```

## Scenarios Covered
1. **Empty Mandatory Fields:** Submits an empty form and verifies that required fields are highlighted as invalid.
2. **Invalid Email Format:** Enters an incorrectly formatted email and verifies the validation failure.
3. **Invalid Mobile Number:** Enters a short mobile number and verifies validation.
4. **Successful Submission:** Fills all required fields properly and verifies the success modal pops up.

## Prerequisites
- Python 3.8+ installed
- Google Chrome browser installed

## Installation Steps

1. **Clone or Download the Repository:**
   Navigate to the project directory in your terminal.

2. **Create a Virtual Environment (Optional but recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   ```

3. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
   *This will install `pytest` and `selenium`.*

## Execution Steps

To run the automated tests, simply execute the following command from the root of the project:

```bash
pytest
```

If you want to see standard output (print statements) and detailed test execution, run:
```bash
pytest -v -s
```

## Key Features & Interview Talking Points
* **Page Object Model (POM):** Clean separation of concerns between test logic and UI representation.
* **Explicit Waits:** We use `WebDriverWait` in `base_page.py` instead of brittle `time.sleep()` calls to handle dynamic page loading reliably.
* **Selenium Manager:** Automatically handles the browser driver binaries, avoiding manual setup issues.
* **Pytest Fixtures:** Used `conftest.py` for elegant driver setup and teardown, keeping the test files extremely clean.
