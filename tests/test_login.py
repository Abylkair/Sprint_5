from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec

from locators import DeskLocators as DL
from data import REGISTERED_USER, MESSAGES
from config import BASE_URL


class TestLogin:
    def test_login_existing_credentials(self, driver: WebDriver):
        driver.get(BASE_URL)

        WebDriverWait(driver, 5).until(ec.element_to_be_clickable(DL.HEADER_BUTTON_REGISTRATION)).click()
        
        WebDriverWait(driver, 5).until(ec.visibility_of_all_elements_located(DL.POP_INPUTS))
        driver.find_element(*DL.POP_INPUT_EMAIL).send_keys(REGISTERED_USER['email'])
        driver.find_element(*DL.POP_INPUT_PASSWORD).send_keys(REGISTERED_USER['password'])

        WebDriverWait(driver, 5).until(ec.element_to_be_clickable(DL.POP_BUTTON_ENTER)).click()
        
        WebDriverWait(driver, 5).until(ec.invisibility_of_element_located(DL.POP_UP))
        WebDriverWait(driver, 5).until(ec.visibility_of_element_located(DL.HEADER_USER_AVATAR))
        
        assert driver.find_element(*DL.HEADER_USER_AVATAR).is_displayed()
        assert driver.find_element(*DL.HEADER_USER_NAME).text == MESSAGES['USER_NAME']