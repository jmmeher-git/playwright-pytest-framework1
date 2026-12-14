import json
# import os

import pytest
from dotenv import load_dotenv
from playwright.sync_api import expect
# from playwright.sync_api import Page, expect

# from pages.login_page import LoginPage

# load_dotenv()

with open("test_data/users.json") as f:
    test_users = json.load(f)

@pytest.mark.parametrize("user_data", test_users)
def test_login_ddt(login_page, user_data):
    # base_url = os.getenv("BASE_URL")
    # login_page = LoginPage(page)

    username = user_data["username"]
    password = user_data["password"]
    message = user_data["expected"]

    # login_page.navigate(base_url)
    login_page.login(username, password)

    if user_data["is_valid"]:
        expect(login_page.page_title).to_have_text(message)
    else:
        expect(login_page.error_msg).to_contain_text(message)





