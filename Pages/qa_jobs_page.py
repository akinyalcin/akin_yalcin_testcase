import time
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
from .base_page import BasePage

class QAJobsPage(BasePage):
    SEE_ALL_JOBS_BTN = (By.XPATH, "//a[contains(text(),'See all QA jobs')]")
    LOCATION_FILTER = (By.ID, "select2-filter-by-location-container")
    DEPARTMENT_FILTER = (By.ID, "select2-filter-by-department-container")
    JOB_LIST = (By.ID, "jobs-list")

    def open_all_jobs(self):
        self.click(self.SEE_ALL_JOBS_BTN)

    def apply_filter_location(self, location):
        self.click(self.LOCATION_FILTER)
        time.sleep(2)
        self.click((By.XPATH, f"//li[contains(text(),'{location}')]"))
        time.sleep(2)

    def apply_filter_department(self, department):
        self.click(self.DEPARTMENT_FILTER)
        time.sleep(2)
        self.click((By.XPATH, f"//li[contains(text(),'{department}')]"))
        time.sleep(2)

    def verify_jobs_listed(self, location, department):
        # Wait for job list container
        jobs_container = self.get_element(self.JOB_LIST)
        jobs = jobs_container.find_elements(By.CSS_SELECTOR, "div.position-list-item")
        assert len(jobs) > 0, "No jobs found after filtering!"

        first_job_title = None

        for idx, job in enumerate(jobs, start=1):
            title = job.find_element(By.CSS_SELECTOR, "p.position-title").text.strip()
            dept = job.find_element(By.CSS_SELECTOR, "span.position-department").text.strip()
            loc = job.find_element(By.CSS_SELECTOR, "div.position-location").text.strip()

            if idx == 1:
                first_job_title = title

            assert department in dept, f"Unexpected department: {dept}"
            assert location in loc, f"Unexpected location: {loc}"

        return first_job_title

    def go_to_first_job_application(self):
        jobs_container = self.get_element(self.JOB_LIST)
        jobs = jobs_container.find_elements(By.CSS_SELECTOR, "div.position-list-item")
        assert len(jobs) > 0, "No jobs available to apply!"

        first_job = jobs[0]
        ActionChains(self.driver).move_to_element(first_job).perform()
        time.sleep(1)

        view_role_btn = first_job.find_element(By.CSS_SELECTOR, "a.btn-navy")
        parent_window = self.driver.current_window_handle
        view_role_btn.click()
        time.sleep(2)

        # Switch to new tab
        for window in self.driver.window_handles:
            if window != parent_window:
                self.driver.switch_to.window(window)
                break

        assert "jobs.lever.co" in self.driver.current_url, f"Unexpected URL: {self.driver.current_url}"

        lever_title = self.get_element((By.CSS_SELECTOR, "div.posting-headline h2")).text.strip()
        apply_btn = self.get_element((By.XPATH, "//a[contains(text(),'Apply')]"))
        assert apply_btn.is_displayed(), "Apply button not found!"

        return lever_title
