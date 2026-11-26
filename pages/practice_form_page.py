from pages.base_page import BasePage
from utils.locators import PracticeFormLocators

class PracticeFormPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.url = "https://demoqa.com/automation-practice-form"

    def open(self):
        """Navigate to the practice form page."""
        self.driver.get(self.url)

    def fill_first_name(self, first_name):
        self.enter_text(PracticeFormLocators.FIRST_NAME, first_name)

    def fill_last_name(self, last_name):
        self.enter_text(PracticeFormLocators.LAST_NAME, last_name)

    def fill_email(self, email):
        self.enter_text(PracticeFormLocators.EMAIL, email)

    def select_gender(self):
        self.scroll_to_element(PracticeFormLocators.GENDER_MALE)
        self.click_element(PracticeFormLocators.GENDER_MALE)

    def fill_mobile(self, mobile):
        self.enter_text(PracticeFormLocators.MOBILE_NUMBER, mobile)

    def click_submit(self):
        # The submit button on DemoQA is sometimes hidden by an ad at the bottom, so we scroll to it
        self.scroll_to_element(PracticeFormLocators.SUBMIT_BUTTON)
        # Using Javascript click as a fallback if regular click is intercepted by overlay/ad
        submit_btn = self.find_element(PracticeFormLocators.SUBMIT_BUTTON)
        self.driver.execute_script("arguments[0].click();", submit_btn)

    def fill_mandatory_fields(self, first_name, last_name, gender, mobile):
        """Helper to fill all mandatory fields quickly."""
        self.fill_first_name(first_name)
        self.fill_last_name(last_name)
        if gender.lower() == "male":
            self.select_gender()
        self.fill_mobile(mobile)

    def get_success_modal_title(self):
        """Get the text from the success modal if it appears."""
        if self.is_element_visible(PracticeFormLocators.MODAL_TITLE):
            return self.get_text(PracticeFormLocators.MODAL_TITLE)
        return ""

    def is_field_invalid(self, field_id):
        """
        DemoQA uses HTML5 form validation. When a field is invalid, 
        it usually has a red border via CSS. We can check the DOM properties 
        or check if it matches the ':invalid' pseudo-class.
        """
        script = f"return document.getElementById('{field_id}').matches(':invalid');"
        return self.driver.execute_script(script)
