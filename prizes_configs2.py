from json_dict_processing import create_processor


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


CONFIG_PRIZE = {
    'prize_amount': ['prizeAmount'],
    'prize_amount_adjusted': ['prizeAmountAdjusted'],
    'award_year': (['awardYear'], process_year),
    'category_en': ['category', 'en'],
    'prize_status': ['prizeStatus'],
    'motivation': ['motivation', 'en']
}


def prize_processor():
    """
    Создает процессор для обработки списков призов

    Returns:
        Процессор для призов
    """
    return create_processor(CONFIG_PRIZE, list_processor=True)
