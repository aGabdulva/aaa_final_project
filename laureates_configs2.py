from json_dict_processing import create_processor
from prizes_configs2 import prize_processor


def process_year(year_string: str) -> int:
    """
    Извлекает год из строки даты (формат "YYYY-MM-DD")

    Args:
        year_string: строка даты в формате "YYYY-MM-DD"

    Returns:
        Число: год даты или None в случае ошибки
    """
    if not year_string or not isinstance(year_string, str):
        return None
    else:
        # На случай записи года двумя цифрами, выберем способ с
        # разделением по '-' и выбором первой части
        return int(year_string.split('-')[0])


CONFIG_PERSON = {
    'id': ['id'],
    'name': ['knownName', 'en'],
    'gender': ['gender'],
    'birth_year': (['birth', 'date'], process_year),
    'country_birth': ['birth', 'place', 'country', 'en'],
    'country_now': ['birth', 'place', 'countryNow', 'en'],
    'prizes_relevant': (['nobelPrizes'], prize_processor())
}

CONFIG_ORG = {
    'id': ['id'],
    'name': ['orgName', 'en'],
    'founded_year': (['founded', 'date'], process_year),
    'country_founded': ['founded', 'place', 'country', 'en'],
    'country_now': ['founded', 'place', 'countryNow', 'en'],
    'prizes_relevant': (['nobelPrizes'], prize_processor())
}


def person_processor():
    """
    Cоздает процессор для данных о людях-лауреатах

    Returns:
        Процессор для данных о людях-лауреатах
    """

    return create_processor(CONFIG_PERSON)


def org_processor():
    """
    Cоздает процессор для данных о организациях-лауреатах

    Returns:
        Процессор для данных о организациях-лауреатах
    """

    return create_processor(CONFIG_ORG)
