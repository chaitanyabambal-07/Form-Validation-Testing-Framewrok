from selenium.webdriver.common.by import By

class PracticeFormLocators:
    # Form Fields
    FIRST_NAME = (By.ID, "firstName")
    LAST_NAME = (By.ID, "lastName")
    EMAIL = (By.ID, "userEmail")
    # For radio buttons in DemoQA, clicking the label next to the input is more reliable
    GENDER_MALE = (By.XPATH, "//label[@for='gender-radio-1']")
    MOBILE_NUMBER = (By.ID, "userNumber")
    
    # Submit Button
    SUBMIT_BUTTON = (By.ID, "submit")
    
    # Validation checking
    FORM = (By.ID, "userForm")
    
    # Success Modal
    MODAL_TITLE = (By.ID, "example-modal-sizes-title-lg")
    CLOSE_MODAL_BUTTON = (By.ID, "closeLargeModal")
