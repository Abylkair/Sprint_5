REGISTERED_USER = {
    'email': 'peter.parker@gmail.com',
    'password': 'spider123'
}


INVALID_EMAILS = [
    'spiderman',                          # Без @ вообще
    'peter@queens',                       # Нет доменной зоны
    'maryjane@dailybugle',                # Нет точки
    'venom@symbiont.',                    # Точка в конце
    'otto@.octavius',                     # Точка после @
    '@aunt.may',                          # Пусто до @
    'green.goblin',                       # Вообще без @
    'miles.morales@brooklyn',             # Нет доменной зоны
    'gwen@stacy..com',                    # Две точки подряд
    ' @ . '                               # Только пробелы и точки
]


MESSAGES = {
    'UNAUTHORIZED_CREATE_AD': 'Чтобы разместить объявление, авторизуйтесь',
    'ERROR_MESSAGE': 'Ошибка',
    'USER_NAME': 'User.'
}