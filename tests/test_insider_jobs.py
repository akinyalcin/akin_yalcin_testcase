import time
import unittest
import selenium
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import platform
from Pages.home_page import HomePage
from Pages.career_page import CareersPage
from Pages.qa_jobs_page import QAJobsPage

class InsiderJobsTest(unittest.TestCase):
    """Automated test for QA job application flow.
    Steps:
    1. Open Home Page and accept cookies.
    2. Navigate to Careers page and verify key sections.
    3. Open QA Careers page and click 'See all QA jobs'.
    4. Filter jobs by 'Istanbul, Turkiye' and 'Quality Assurance'.
    5. Verify filtered jobs and print titles.
    6. Open first job application and verify URL and title.
    """

    def setUp(self):
        options = Options()
        options.binary_location = r"chrome.exe path"  # Update with your Chrome path
        service = Service(r"chrome_driver_path")  # Update with your chromedriver path
        self.driver = webdriver.Chrome(service=service, options=options)
        self.driver.maximize_window()
        self.home = HomePage(self.driver)
        self.careers = CareersPage(self.driver)
        self.qa_jobs = QAJobsPage(self.driver)
        self.print_environment_info()

    def print_environment_info(self):
        caps = self.driver.capabilities
        print("\n=== TEST ENVIRONMENT INFO ===")
        print(f"OS: {platform.system()} {platform.release()} ({platform.version()})")
        print(f"Python: {platform.python_version()}")
        print(f"Selenium: {selenium.__version__}")
        print(f"Browser: {caps['browserName'].title()} {caps['browserVersion']}")
        print(f"Driver: ChromeDriver {caps.get('chrome', {}).get('chromedriverVersion', 'N/A').split(' ')[0]}")
        print("==============================\n")

    def test_qa_jobs_flow(self):
        # Step 1: Open Home Page
        print("\n🚀 Starting Insider QA Jobs Test...\n")
        print("Step 1: Open Home Page and accept cookies.")
        self.home.open("https://useinsider.com/")
        self.assertIn("Insider", self.driver.title)
        time.sleep(3)
        self.home.accept_cookies()

        # Step 2: Navigate to Careers
        print("Step 2: Navigate to Careers page and verify key sections.")
        self.home.go_to_careers()
        self.careers.verify_blocks_present()

        # Step 3: Open QA Page
        print("Step 3: Open QA Careers page and click 'See all QA jobs'.")
        self.careers.open("https://useinsider.com/careers/quality-assurance/")
        self.qa_jobs.open_all_jobs()
        time.sleep(15)

        # Step 4: Filter by Istanbul + QA
        print("Step 4: Filter jobs by 'Istanbul, Turkiye' and 'Quality Assurance'.")
        self.qa_jobs.apply_filter_location("Istanbul, Turkiye")
        self.qa_jobs.apply_filter_department("Quality Assurance")

        # Step 5: Get first job title
        print("Step 5: Verify filtered jobs and print titles.")
        first_job_title = self.qa_jobs.verify_jobs_listed("Istanbul, Turkiye", "Quality Assurance")

        # Step 6: Open job application form and verify
        print("Step 6: Open first job application and verify URL and title.")
        lever_title = self.qa_jobs.go_to_first_job_application()

        # Step 7: Assertions
        self.assertIn("jobs.lever.co", self.driver.current_url)
        self.assertEqual(first_job_title, lever_title)
        print("\n✅ Test completed successfully!")

    def tearDown(self):
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()
