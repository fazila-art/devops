import pytest
from selenium import webdriver  
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time

@pytest.fixture
def setup_teardown():
    # Setup: lauch browser
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    
    yield driver #give the driver to test
    # Teardown: close browser after test
    driver.quit()


def test_addition(setup_teardown):
    driver=setup_teardown
    driver.get("http://localhost:8000/index.html")
    driver.find_element(By.ID,"num1").send_keys("30")
    driver.find_element(By.ID,"num2").send_keys("20")
    driver.find_element(By.TAG_NAME,"button").click()
    time.sleep(1)
    result=driver.find_element(By.ID,"result").text
    assert "50" in result, f"Expected 50, but got: {result}"
    print("Test Passed")