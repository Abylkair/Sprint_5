import random
import string
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from config import BASE_URL


@pytest.fixture(params=["window-size=1400,800"])
def driver(request):
    chrome_options = Options()
    chrome_options.add_argument("--incognito")
    chrome_options.add_argument(request.param)
    driver_instance = webdriver.Chrome(options=chrome_options)
    yield driver_instance
    driver_instance.quit()


@pytest.fixture
def base_url():
    return BASE_URL


@pytest.fixture
def generate_email():
    username = ''.join(random.choices(string.ascii_lowercase, k=10))
    domain = random.choice(["example.com", "yandex.ru", "test.com"])
    return f"{username}@{domain}"


@pytest.fixture
def ad_data():
    return {
        "name": f"Тестовый товар {random.randint(1, 999)}",
        "description": "Отличное состояние, почти новый",
        "price": random.randint(100, 10000)
    }