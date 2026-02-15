from .base_page import BasePage


class HomePage(BasePage):
    URL = "https://www.automationexercise.com/"

    SIGNUP_LOGIN_BTN = "a[href='/login']"

    def go_to_login(self):
        self.open(self.URL)
        self.page.click(self.SIGNUP_LOGIN_BTN)
