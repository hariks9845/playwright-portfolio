# Playwright Automation Portfolio

A Python-based test automation framework utilizing **Playwright** and **Pytest** to test web application functionalities. This repository demonstrates modern automated UI testing practices using the Page Object Model (POM) design pattern.

## 📁 Project Structure

```text
playwright-portfolio/
│
├── pages/
│   └── login_page.py       # Page Object containing locators and actions for Login
│
├── tests/
│   └── test_login.py       # Test cases validating the login functionality
│
├── conftest.py             # Pytest configuration & environment discovery setup
├── pytest.ini              # Test runner configurations and path parameters
├── requirements.txt        # Project dependencies
└── README.md               # Project documentation

================================================= test session starts =================================================
platform darwin -- Python 3.10.8, pytest-9.1.1, pluggy-1.6.0
rootdir: /Users/harikav/Desktop/playwright-portfolio
plugins: base-url-2.1.0, playwright-0.8.0
collected 2 items                                                                                                     

tests/test_login.py F.                                                                                          [100%]

====================================================== FAILURES =======================================================
___________________________________________ test_successful_login[chromium] ___________________________________________

page = <Page url='https://www.saucedemo.com/inventory.html'>

    def test_successful_login(page: Page):
        login_page = LoginPage(page)
        login_page.navigate()
        login_page.login("standard_user", "secret_sauce")
    
        # Assertions verify the software works as expected
        assert "inventory.html" in page.url
>       assert page.locator(".title").has_text("Products")
E       AttributeError: 'Locator' object has no attribute 'has_text'

tests/test_login.py:12: AttributeError
=============================================== short test summary info ===============================================
FAILED tests/test_login.py::test_successful_login[chromium] - AttributeError: 'Locator' object has no attribute 'has_text'
============================================= 1 failed, 1 passed in 9.10s =============================================
