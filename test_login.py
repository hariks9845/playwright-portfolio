import pytest
from playwright.sync_api import Page
from pages.login_page import LoginPage

def test_successful_login(page: Page):
    login_page = LoginPage(page)
    login_page.navigate()
    login_page.login("standard_user", "secret_sauce")
    
    # Assertions verify the software works as expected
    assert "inventory.html" in page.url
    assert page.locator(".title").has_text("Products")

def test_invalid_login_shows_error(page: Page):
    login_page = LoginPage(page)
    login_page.navigate()
    login_page.login("locked_out_user", "secret_sauce")
    
    assert login_page.error_message.is_visible()