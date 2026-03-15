from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import unittest

class NotesTests(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()  # Make sure chromedriver is installed
        self.driver.get("http://localhost:8000/notes/")  # Replace with your page URL
        self.wait = WebDriverWait(self.driver, 10)

    def tearDown(self):
        self.driver.quit()

    def test_notes_can_be_created(self):
        driver = self.driver
        wait = self.wait

        # Fill in title
        title_input = wait.until(EC.presence_of_element_located((By.NAME, "title")))
        title_input.send_keys("Test Note")

        # Fill in description
        desc_input = driver.find_element(By.NAME, "description")
        desc_input.send_keys("This is a valid note description.")

        # Submit the form
        submit_button = driver.find_element(By.XPATH, '//button[@type="submit"]')
        submit_button.click()

        # Verify note is created
        note_text = wait.until(EC.presence_of_element_located((By.XPATH, '//div[contains(text(), "Test Note")]')))
        self.assertTrue(note_text.is_displayed())

    def test_error_occurs_if_description_is_less_than_10_chars_long(self):
        driver = self.driver
        wait = self.wait

        # Fill in title
        title_input = wait.until(EC.presence_of_element_located((By.NAME, "title")))
        title_input.send_keys("Short Desc Test")

        # Fill in short description
        desc_input = driver.find_element(By.NAME, "description")
        desc_input.send_keys("short")

        # Submit the form
        submit_button = driver.find_element(By.XPATH, '//button[@type="submit"]')
        submit_button.click()

        # Verify error message appears
        error_msg = wait.until(EC.presence_of_element_located((By.CLASS_NAME, "errorlist")))
        self.assertIn("Ensure this value has at least 10 characters", error_msg.text)


if __name__ == "__main__":
    unittest.main()