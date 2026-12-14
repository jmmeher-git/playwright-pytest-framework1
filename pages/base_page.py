from playwright.sync_api import Page, Locator

class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def navigate(self, url: str):
        self.page.goto(url)

    # def fill_text(self, locator: Locator, value: str):
    #     locator.wait_for(state="visible")
    #     locator.fill(value)

    def fill_text(self, locator: Locator | str, value: str):
        if isinstance(locator, str):
            self.page.fill(locator, value)
        else:
            locator.fill(value)

    # def click_element(self, locator: Locator):
    #     locator.wait_for(state="visible")
    #     locator.click()

    def click_element(self, locator: Locator | str):
        if isinstance(locator, str):
            self.page.locator(locator).wait_for(state="visible")
            self.page.click(locator)
        else:
            locator.wait_for(state="visible")
            locator.click()

    def get_text(self, locator: Locator):
        locator.wait_for(state="visible")
        return locator.text_content()
