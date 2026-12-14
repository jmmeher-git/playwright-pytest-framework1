from playwright.sync_api import Page
from pages.base_page import BasePage

class LoginPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.user_name_field = page.locator("#user-name")
        self.password_field = page.locator("#password")
        self.login_button = page.locator("#login-button")
        self.page_title = page.locator(".title")
        self.error_msg = page.locator("[data-test='error']")

    def login(self, username: str, password: str):
        self.fill_text(self.user_name_field, username)
        self.fill_text(self.password_field, password)
        self.click_element(self.login_button)
