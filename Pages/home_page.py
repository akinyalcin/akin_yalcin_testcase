from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException
from .base_page import BasePage

class HomePage(BasePage):
    COMPANY_MENU = (By.XPATH, "//a[contains(text(),'Company')]")
    CAREERS_LINK = (By.XPATH, "//a[contains(text(),'Careers')]")
    COOKIE_ACCEPT_BTN = (By.ID, "wt-cli-accept-all-btn")

    def accept_cookies(self):
        try:
            self.click(self.COOKIE_ACCEPT_BTN)
        except TimeoutException:
            pass

    def go_to_careers(self):
        self.click(self.COMPANY_MENU)
        self.click(self.CAREERS_LINK)
