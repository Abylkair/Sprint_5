import random
import string

def generate_unique_email():
    """Генерирует уникальный email для регистрации"""
    username = ''.join(random.choices(string.ascii_lowercase, k=10))
    domain = random.choice(["example.com", "yandex.ru", "test.com"])
    return f"{username}@{domain}"

def generate_ad_data():
    """Генерирует случайные данные для объявления"""
    return {
        "name": f"Тестовый товар {random.randint(1, 999)}",
        "description": "Отличное состояние, почти новый",
        "price": random.randint(100, 10000)
    }