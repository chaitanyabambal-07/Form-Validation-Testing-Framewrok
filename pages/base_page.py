from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

class BasePage:
    """
    BasePage contains common methods that all page objects can inherit.
    This hides the raw Selenium calls and makes the code cleaner.
    """
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)  # Default explicit wait of 10 seconds

    def find_element(self, locator):
        """Wait for an element to be present and return it."""
        return self.wait.until(EC.presence_of_element_located(locator))

    def click_element(self, locator):
        """Wait for an element to be clickable and click it."""
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def enter_text(self, locator, text):
        """Wait for an input field to be visible, clear it, and enter text."""
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        """Wait for an element to be visible and return its text."""
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.text

    def is_element_visible(self, locator, timeout=5):
        """Check if an element is visible within a specific timeout."""
        try:
            WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False
            
    def scroll_to_element(self, locator):
        """Scroll the page until the element is in view."""
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
