import random
import string

def generate_unique_email():
    """Генерирует уникальный email для регистрации"""
    random_string = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"test_{random_string}@example.com"

def get_existing_user():
    """Возвращает данные уже существующего пользователя"""
    # ЗАМЕНИ НА РЕАЛЬНЫЕ ДАННЫЕ ПОЛЬЗОВАТЕЛЯ
    return {
        "email": "existing_user@example.com",
        "password": "123456"
    }

def get_ad_data():
    """Данные для создания объявления"""
    return {
        "title": "Тестовый товар",
        "description": "Отличное состояние, почти новый",
        "price": "1500",
        "category": "Электроника",
        "city": "Москва"
    }