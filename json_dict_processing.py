from typing import Union, List


def extract_nested_value(
        obj: Union[dict, List[dict]],
        keys: List[str]
        ) -> Union[str, int]:
    """
    Извлекает значение из вложенных структур данных по цепочке ключей.

    Args:
        obj: Словарь или список словарей, из которого нужно излуечь значение
        keys: Список ключей, образующих цепочку ключей

    Returns:
        Число либо строка
    """
    current_value = obj
    # Если obj словарь, то реализуем данную логику:
    # если в словаре есть данный ключ key, то берем значение по данному ключу,
    # проходимся так по всем ключам, т.к. некоторые ключи из цепочки могут
    # отсутствовать для некоторых записей
    for key in keys:
        if isinstance(current_value, dict) and key in current_value:
            current_value = current_value[key]
        # Продолжить, когда дойду до призов
        elif isinstance(current_value, list) and isinstance(key, int) \
                and 0 <= key < len(current_value):
            current_value = current_value[key]
        else:
            return None

    return current_value


def process_dictionary_with_config(dictionary: dict, config: dict) -> dict:
    """
    Преобразует словарь в плоский словарь вида {attribute: value}

    Args:
        dictionaty: Словарь для обработки, может содержать вложенности
        config: Конфиг, по которому обрабатываем словарь. Представляет \
                собой словарь вида: \
                {'атрибут_который_берем_сырым': ['путь', 'к', 'данным'], \
                или \
                'атрибут_который_нужно_обработать': (['путь', 'к', 'данным'], \
                функция_обработки)}

    Returns:
        Плоский словарь вида {attribute: value}
    """
    result = {}
    for attribute_name, config_val in config.items():
        # Если конфиг - список, то просто извлекаем сырой аттрибут
        if isinstance(config_val, list):
            result[attribute_name] = extract_nested_value(
                dictionary,
                config_val
            )
        # Если кортеж длины 2, то обрабатываем с помощью функции
        elif isinstance(config_val, tuple) and len(config_val) == 2:
            keys, proccesing_func = config_val
            value_before_process = extract_nested_value(dictionary, keys)
            if value_before_process:
                result[attribute_name] = proccesing_func(value_before_process)
        else:
            raise ValueError(f"Невозможно применить для {attribute_name}")

    return result


def process_list_of_dicts_with_config(
        list_of_dicts: List[dict],
        config: dict
        ) -> List[dict]:
    """
    Преобразует список словарей в список плоских словарей вида

    Args:
        list_of_dicts: Список словарей для обработки
        config: Конфиг, по которому обрабатываем словарь. Представляет \
                собой словарь вида: \
                {'атрибут_который_берем_сырым': ['путь', 'к', 'данным'], \
                или \
                'атрибут_который_нужно_обработать': (['путь', 'к', 'данным'], \
                функция_обработки)}

    Returns:
        Список плоских словарей вида {attribute: value}
    """
    if not isinstance(list_of_dicts, list):
        return []

    return [
        process_dictionary_with_config(item, config) for item in list_of_dicts
    ]


def create_processor(config: dict, list_processor: bool = False):
    """
    Создает готовый процессор с предзагруженной конфигурацией.

    Args:
        config:  Конфиг, по которому обрабатываем словарь. Представляет \
                собой словарь вида: \
                {'атрибут_который_берем_сырым': ['путь', 'к', 'данным'], \
                или \
                'атрибут_который_нужно_обработать': (['путь', 'к', 'данным'], \
                функция_обработки)}
        list_processor: Если True, создает процессор для списков

    Returns:
        Функция-процессор с предзагруженным конфигом
    """
    if list_processor is True:
        def proccesor(laureate_data):
            return process_list_of_dicts_with_config(laureate_data, config)
    else:
        def proccesor(laureate_data):
            return process_dictionary_with_config(laureate_data, config)

    return proccesor
