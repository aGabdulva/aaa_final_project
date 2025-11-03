import copy
import typing


def add_field(data: list[dict], field_name: str,
              default_value: typing.Any = None) -> list[dict]:
    """
    Добавляет новое поле во все словари с указанным значением по умолчанию.

    Args:
        data: Список словарей для модификации
        field_name: Имя добавляемого поля
        default_value: Значение по умолчанию для нового поля

    Returns:
        Новый список словарей с добавленным полем
    """
    new_data = copy.deepcopy(data)
    for elem in new_data:
        elem[field_name] = default_value

    return new_data


def drop_field(data: list[dict], field_name: str) -> list[dict]:
    """
    Удаляет указанное поле из всех словарей в списке.

    Args:
        data: Список плоских словарей для модификации
        field_name: Имя поля для удаления

    Returns:
        Новый список словарей без указанного поля
    """
    new_data = copy.deepcopy(data)
    for elem in new_data:
        elem.pop(field_name)

    return new_data
