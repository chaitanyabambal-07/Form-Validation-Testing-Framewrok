import pytest
from pages.practice_form_page import PracticeFormPage

class TestPracticeForm:
    """
    Test suite for the DemoQA Practice Form validation.
    """

    def test_empty_mandatory_fields(self, driver):
        """Test submitting the form without filling any fields."""
        form_page = PracticeFormPage(driver)
        form_page.open()
        
        # Try to submit the empty form
        form_page.click_submit()
        
        # Assert that mandatory fields are marked as invalid (HTML5 validation)
        assert form_page.is_field_invalid("firstName") == True, "First name should be invalid"
        assert form_page.is_field_invalid("lastName") == True, "Last name should be invalid"
        assert form_page.is_field_invalid("userNumber") == True, "Mobile should be invalid"
        
        # Verify success modal does not appear
        assert form_page.get_success_modal_title() == "", "Success modal should not appear on empty submit"

    def test_invalid_email_format(self, driver):
        """Test submitting an invalid email address."""
        form_page = PracticeFormPage(driver)
        form_page.open()
        
        # Fill mandatory fields
        form_page.fill_mandatory_fields("John", "Doe", "male", "1234567890")
        
        # Fill invalid email
        form_page.fill_email("invalid-email")
        form_page.click_submit()
        
        # Assert email field is marked as invalid
        assert form_page.is_field_invalid("userEmail") == True, "Email field should be marked as invalid"
        
        # Verify success modal does not appear
        assert form_page.get_success_modal_title() == "", "Success modal should not appear for invalid email"

    def test_invalid_mobile_number(self, driver):
        """Test submitting a mobile number with less than 10 digits."""
        form_page = PracticeFormPage(driver)
        form_page.open()
        
        # Fill other mandatory fields
        form_page.fill_first_name("Jane")
        form_page.fill_last_name("Smith")
        form_page.select_gender()
        
        # Mobile number must be exactly 10 digits on DemoQA
        form_page.fill_mobile("12345") 
        form_page.click_submit()
        
        # Assert mobile field is marked as invalid
        assert form_page.is_field_invalid("userNumber") == True, "Mobile number field should be invalid"

    def test_successful_submission(self, driver):
        """Test submitting the form with valid data."""
        form_page = PracticeFormPage(driver)
        form_page.open()
        
        # Fill all mandatory fields with valid data
        form_page.fill_mandatory_fields("Alex", "Johnson", "male", "9876543210")
        form_page.fill_email("alex.johnson@example.com")
        
        form_page.click_submit()
        
        # Assert that the success modal appears with the correct title
        success_text = form_page.get_success_modal_title()
        assert success_text == "Thanks for submitting the form", f"Expected success message, got: '{success_text}'"
