import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

@pytest.fixture
def setup_teardown():
    # Setup: lauch browser
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    
    yield driver #give the driver to test
    # Teardown: close browser after test
    driver.quit()

def test_google_title(setup_teardown):
    driver = setup_teardown
    driver.get("https://www.google.com")
    print("Page title:",driver.title)
    assert "Google" in driver.title, "Test Failed: Title mismatch"