import pytest
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec

from locators import DeskLocators as DL
from data import INVALID_EMAILS, REGISTERED_USER


class TestRegistration:
    def test_registration_valid_unique_credentials(self, driver: WebDriver, base_url, generate_email):
        driver.get(base_url)

        WebDriverWait(driver, 5).until(ec.element_to_be_clickable(DL.HEADER_BUTTON_REGISTRATION)).click()
        WebDriverWait(driver, 5).until(ec.element_to_be_clickable(DL.POP_BUTTON_NO_ACCOUNT)).click()

        WebDriverWait(driver, 5).until(ec.visibility_of_all_elements_located(DL.POP_INPUTS))
        driver.find_element(*DL.POP_INPUT_EMAIL).send_keys(generate_email)
        driver.find_element(*DL.POP_INPUT_PASSWORD).send_keys('1111')
        driver.find_element(*DL.POP_INPUT_SUBMIT_PASSWORD).send_keys('1111')
        
        WebDriverWait(driver, 5).until(ec.element_to_be_clickable(DL.POP_BUTTON_CREATE_ACCOUNT)).click()
        
        WebDriverWait(driver, 5).until(ec.invisibility_of_element_located(DL.POP_UP))
        WebDriverWait(driver, 5).until(ec.visibility_of_element_located(DL.HEADER_USER_AVATAR))
        
        assert driver.find_element(*DL.HEADER_USER_AVATAR).is_displayed()
        assert driver.find_element(*DL.HEADER_USER_NAME).text == 'User.'

    @pytest.mark.parametrize('email', INVALID_EMAILS)
    def test_registration_invalid_email(self, email, driver: WebDriver, base_url):
        driver.get(base_url)

        WebDriverWait(driver, 5).until(ec.element_to_be_clickable(DL.HEADER_BUTTON_REGISTRATION)).click()
        WebDriverWait(driver, 5).until(ec.element_to_be_clickable(DL.POP_BUTTON_NO_ACCOUNT)).click()

        WebDriverWait(driver, 5).until(ec.visibility_of_all_elements_located(DL.POP_INPUTS))
        driver.find_element(*DL.POP_INPUT_EMAIL).send_keys(email)
        
        WebDriverWait(driver, 5).until(ec.element_to_be_clickable(DL.POP_BUTTON_CREATE_ACCOUNT)).click()

        WebDriverWait(driver, 5).until(ec.visibility_of_all_elements_located(DL.POP_INPUT_ERROR))
        inputs_with_errors = driver.find_elements(*DL.POP_INPUT_ERROR)
        input_error_message = driver.find_element(*DL.POP_INPUT_ERROR_MESSAGE).text

        assert len(inputs_with_errors) == 3 and input_error_message == 'Ошибка'

    def test_registration_existing_credentials(self, driver: WebDriver, base_url):
        driver.get(base_url)

        WebDriverWait(driver, 5).until(ec.element_to_be_clickable(DL.HEADER_BUTTON_REGISTRATION)).click()
        WebDriverWait(driver, 5).until(ec.element_to_be_clickable(DL.POP_BUTTON_NO_ACCOUNT)).click()

        WebDriverWait(driver, 5).until(ec.visibility_of_all_elements_located(DL.POP_INPUTS))
        driver.find_element(*DL.POP_INPUT_EMAIL).send_keys(REGISTERED_USER['email'])
        driver.find_element(*DL.POP_INPUT_PASSWORD).send_keys(REGISTERED_USER['password'])
        driver.find_element(*DL.POP_INPUT_SUBMIT_PASSWORD).send_keys(REGISTERED_USER['password'])
        
        WebDriverWait(driver, 5).until(ec.element_to_be_clickable(DL.POP_BUTTON_CREATE_ACCOUNT)).click()
        
        WebDriverWait(driver, 5).until(ec.visibility_of_all_elements_located(DL.POP_INPUT_ERROR))
        inputs_with_errors = driver.find_elements(*DL.POP_INPUT_ERROR)
        input_error_message = driver.find_element(*DL.POP_INPUT_ERROR_MESSAGE).text

        assert len(inputs_with_errors) == 3 and input_error_message == 'Ошибка'