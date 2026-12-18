# API Testing Framework with Python

[![API Testing - Automated Tests](https://github.com/RachelKle/api-testing-python/actions/workflows/tests.yml/badge.svg)](https://github.com/RachelKle/api-testing-python/actions/workflows/tests.yml)

## Project Overview

This project is a REST API testing framework developed with Python, Requests, and Pytest.

It uses the **Restful Booker API** to practice and demonstrate API testing techniques, including CRUD operations, positive and negative test scenarios, parametrized tests, HTML reporting, and Continuous Integration.

## Technologies Used

- Python 3.13
- Requests
- Pytest
- pytest-html
- Git and GitHub
- GitHub Actions

## Project Structure

```text
api-testing-python/
│
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── api/
│   ├── __init__.py
│   └── booking_api.py
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   └── test_booking.py
│
├── reports/
│   └── reporte.html
│
├── pytest.ini
├── requirements.txt
├── .gitignore
└── README.md
```

## Test Scenarios

The framework currently includes **11 automated test cases**:

| Test Scenario | HTTP Method |
|---|---|
| Retrieve all bookings | GET |
| Retrieve an existing booking | GET |
| Create a new booking | POST |
| Update an existing booking | PUT |
| Partially update a booking | PATCH |
| Delete a booking | DELETE |
| Retrieve a non-existing booking | GET |
| Create a booking with incomplete data | POST |
| Retrieve bookings with invalid IDs | GET (Parameterized) |

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/RachelKle/api-testing-python.git
```

### 2. Navigate to the project directory

```bash
cd api-testing-python
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## Running the Tests

Run all automated tests:

```bash
pytest -v
```

## HTML Test Report

Generate an HTML report:

```bash
pytest -v --html=reports/reporte.html --self-contained-html
```

Open the report in your browser to review the test results.

## Continuous Integration (CI)

This project uses **GitHub Actions** to automatically execute the test suite when code is pushed to the `main` branch or when a pull request is created.

The workflow:

1. Checks out the repository.
2. Sets up Python.
3. Installs project dependencies.
4. Executes the automated tests.
5. Uploads the HTML test report as a workflow artifact.

## Latest Test Results

- **Total test cases:** 11
- **Passed:** 11
- **Failed:** 0
- **Execution status:** Successful

Tests were successfully executed locally and through GitHub Actions.

## API Under Test

[Restful Booker API](https://restful-booker.herokuapp.com/)

This is a public demo API used for learning and testing purposes.

## Author

**Raquel Klepache**

QA Automation | Python | Pytest | API Testing | Playwright

[GitHub Profile](https://github.com/RachelKle)