import pytest
from dotenv import load_dotenv
from playwright.sync_api import expect
from utils.excel_reader import get_excel_data

@pytest.mark.parametrize("user_data", get_excel_data("test_data/users.xlsx"))
def test_login_ddt(login_page, user_data):
    # base_url = os.getenv("BASE_URL")
    # login_page = LoginPage(page)

    username = user_data["username"]
    password = user_data["password"]
    message = user_data["expected"]

    # login_page.navigate(base_url)
    login_page.login(username, password)

    if login_page.page_title.is_visible():
        print("Text displayed:", message)
        expect(login_page.page_title).to_have_text(message)
    else:
        print("Text displayed:", message)
        expect(login_page.error_msg).to_contain_text(message)