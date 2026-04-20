import random
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec

from locators import DeskLocators as DL
from data import REGISTERED_USER


class TestCreateAd:
    def test_create_ad_unauthorized(self, driver: WebDriver, base_url):
        driver.get(base_url)

        WebDriverWait(driver, 5).until(ec.element_to_be_clickable(DL.HEADER_BUTTON_CREATE_AD)).click()
        
        WebDriverWait(driver, 5).until(ec.visibility_of_element_located(DL.POP_LABEL))
        pop_label_text = driver.find_element(*DL.POP_LABEL).text

        assert pop_label_text == 'Чтобы разместить объявление, авторизуйтесь'
    
    def test_create_ad_authorized(self, driver: WebDriver, base_url, ad_data):
        driver.get(base_url)

        WebDriverWait(driver, 5).until(ec.element_to_be_clickable(DL.HEADER_BUTTON_REGISTRATION)).click()
        
        WebDriverWait(driver, 5).until(ec.visibility_of_all_elements_located(DL.POP_INPUTS))
        driver.find_element(*DL.POP_INPUT_EMAIL).send_keys(REGISTERED_USER['email'])
        driver.find_element(*DL.POP_INPUT_PASSWORD).send_keys(REGISTERED_USER['password'])

        WebDriverWait(driver, 5).until(ec.element_to_be_clickable(DL.POP_BUTTON_ENTER)).click()
        
        WebDriverWait(driver, 5).until(ec.invisibility_of_element_located(DL.POP_UP))
        WebDriverWait(driver, 5).until(ec.element_to_be_clickable(DL.HEADER_BUTTON_CREATE_AD)).click()

        WebDriverWait(driver, 5).until(ec.visibility_of_element_located(DL.CREATE_INPUT_NAME))
        driver.find_element(*DL.CREATE_INPUT_NAME).send_keys(ad_data['name'])
        driver.find_element(*DL.CREATE_INPUT_PRICE).send_keys(str(ad_data['price']))
        driver.find_element(*DL.CREATE_TEXTAREA_DESCRIPTION).send_keys(ad_data['description'])

        WebDriverWait(driver, 5).until(ec.element_to_be_clickable(DL.CREATE_DROPDOWN_CITY_ARROW)).click()
        WebDriverWait(driver, 5).until(ec.visibility_of_all_elements_located(DL.CREATE_DROPDOWN_CITY_BUTTONS))
        cities = driver.find_elements(*DL.CREATE_DROPDOWN_CITY_BUTTONS)
        random.choice(cities).click()

        WebDriverWait(driver, 5).until(ec.element_to_be_clickable(DL.CREATE_DROPDOWN_CATEGORY_ARROW)).click()
        WebDriverWait(driver, 5).until(ec.visibility_of_all_elements_located(DL.CREATE_DROPDOWN_CATEGORY_BUTTONS))
        categories = driver.find_elements(*DL.CREATE_DROPDOWN_CATEGORY_BUTTONS)
        random.choice(categories).click()

        WebDriverWait(driver, 5).until(ec.element_to_be_clickable(DL.CREATE_FIELDSET_CONDITIONS_ACTIVE)).click()
        WebDriverWait(driver, 5).until(ec.visibility_of_all_elements_located(DL.CREATE_FIELDSET_CONDITIONS_REGULAR))
        conditions = driver.find_elements(*DL.CREATE_FIELDSET_CONDITIONS_REGULAR)
        random.choice(conditions).click()

        WebDriverWait(driver, 5).until(ec.element_to_be_clickable(DL.CREATE_BUTTON_PUBLISH)).click()
        
        WebDriverWait(driver, 5).until(ec.visibility_of_element_located(DL.HOMEPAGE))
        WebDriverWait(driver, 5).until(ec.element_to_be_clickable(DL.HEADER_USER_AVATAR)).click()

        # Исправлено: берём ПЕРВОЕ объявление (самое новое), а не последнее
        WebDriverWait(driver, 5).until(ec.visibility_of_element_located((By.XPATH, "(.//div[@class='card']/div[@class='description'])[1]")))
        first_card_description = driver.find_element(By.XPATH, "(.//div[@class='card']/div[@class='description'])[1]")
        entity_name = first_card_description.find_element(*DL.PROFILE_CARD_NAME).text
        entity_price = first_card_description.find_element(*DL.PROFILE_CARD_PRICE).text.replace(' ', '').replace('₽', '')
        
        assert ad_data['name'] == entity_name
        assert str(ad_data['price']) == entity_price