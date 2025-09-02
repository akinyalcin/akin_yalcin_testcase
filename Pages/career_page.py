from selenium.webdriver.common.by import By
from .base_page import BasePage

class CareersPage(BasePage):
    LOCATIONS_BLOCK = (By.ID, "career-our-location")
    TEAMS_BLOCK = (By.ID, "career-find-our-calling")
    LIFE_BLOCK = (By.XPATH, "//h2[contains(text(),'Life at Insider')]")

    def verify_blocks_present(self):
        assert self.get_element(self.LOCATIONS_BLOCK).is_displayed()
        assert self.get_element(self.TEAMS_BLOCK).is_displayed()
        assert self.get_element(self.LIFE_BLOCK).is_displayed()
