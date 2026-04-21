from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.remote.webdriver import WebDriver

from locators import DeskLocators as DL
from data import REGISTERED_USER
from config import BASE_URL


class TestLogout:
    def test_logout(self, driver: WebDriver):
        driver.get(BASE_URL)
        wait = WebDriverWait(driver, 5)
        
        wait.until(EC.element_to_be_clickable(DL.HEADER_BUTTON_REGISTRATION)).click()
        
        wait.until(EC.presence_of_element_located(DL.POP_INPUT_EMAIL)).send_keys(REGISTERED_USER["email"])
        driver.find_element(*DL.POP_INPUT_PASSWORD).send_keys(REGISTERED_USER["password"])
        driver.find_element(*DL.POP_BUTTON_ENTER).click()
        
        wait.until(EC.presence_of_element_located(DL.HEADER_USER_AVATAR))
        
        driver.find_element(*DL.HEADER_BUTTON_LOGOUT).click()
        
        wait.until(EC.presence_of_element_located(DL.HEADER_BUTTON_REGISTRATION))
        assert driver.find_element(*DL.HEADER_BUTTON_REGISTRATION).is_displayed()