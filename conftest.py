import pytest
from selenium import webdriver

@pytest.fixture(scope="function")
def driver():
    """
    Setup and teardown for the WebDriver.
    Runs for each test function.
    """
    # Initialize Chrome options
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    
    # Initialize WebDriver (Selenium 4.6+ auto-manages the driver)
    driver = webdriver.Chrome(options=options)
    
    # Implicit wait as a fallback (though explicit waits are preferred)
    driver.implicitly_wait(10)
    
    yield driver  # Provide the fixture value
    
    # Teardown: Close the browser after the test
    driver.quit()
