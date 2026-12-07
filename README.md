# saucedemo-capstone-testing
[![Capstone CI Pipeline](https://github.com/yerkyebulanmyeiramkhan-wq/saucedemo-capstone-testing/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/yerkyebulanmyeiramkhan-wq/saucedemo-capstone-testing/actions/workflows/ci.yml)
ENGR403 Software Testing Capstone Project using pytest, Playwright, Page Object Model, and GitHub Actions to test the SauceDemo e-commerce application.

## Continuous Integration (CI)

This project uses GitHub Actions to automatically execute
pytest tests whenever changes are pushed to the main branch.

The CI pipeline performs the following operations:

- Configures the Python environment.
- Installs project dependencies.
- Installs the Playwright Chromium browser.
- Executes automated tests using pytest.

This pipeline supports early defect detection, regression
testing, and improved software reliability.
