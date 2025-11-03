import copy
from typing import List, Dict, Union, Callable


def where(data: list[dict], condition: str, type: int = 2) -> list[dict]:
    """
    Применяет фильтрацию по списку плоских словарей.

    К условию есть несколько требований:
        1. Тип данных условия - строка
        2. Если необходимо использовать поле с именем 'field' из списка
           'data_name' то в условии используем dt['field']
        3. В условии необходимо использовать стандартный синтакс Python для
           условий
        4. Условием считается функция, возвращающая True или False
        5. Используйте двойные кавычки

    Args:
        data: Список плоских словарей для фильтрации
        condition: Условие, соотвествующее требованиям(см. выше)
        type: По умолчанию фильтруем весь список.
              Когда type равен 0, фильтруем только по организациям.
              Когда type равен 1, фильтруем только по людям.

    Returns:
        Отфильтрованный список плоских словарей

    Examples:
        >>> example = [
        ...     {'id': 1, 'name': 'Arthur'},
        ...     {'id': 2, 'name': 'Ivan'},
        ...     {'id': 3, 'name': 'Vova'}
        ... ]
        >>> where(example, "dt['id'] >= 2")
        [{'id': 2, 'name': 'Ivan'}, {'id': 3, 'name': 'Vova'}]

        >>> where(example, "dt['name'] == 'Vova'")
        [{'id': 3, 'name': 'Vova'}]
    """
    copy_data = copy.deepcopy(data)
    data_name = 'dt'
    condition_str = f'lambda {data_name}: '
    if type == 1:
        condition_str += f"'country_birth' in {data_name} and "
    elif type == 0:
        condition_str += f"'founded_year' in {data_name} and "
    condition_str += condition
    condition = eval(condition_str)
    new_data = list(filter(lambda x: condition(x), copy_data))

    return new_data


def group_by(data: list[dict], field_names: list) -> list[dict]:
    """
    Группирует список плоских словарей по заданным полям.(аналог GROUP BY из
    SQL)

    Args:
        data: Список плоских словарей для группировки
        field_names: Список полей для группировки (порядок важен)

    Returns:
        Список словарей, где ключами являются уникальные значения(сочетания
        значений) полей, указанных в `field_names`

    Examples:
        >>> example = [
        ...     {'id': 1, 'name': 'Arthur', 'sex': 'm', 'city': 'Msc'},
        ...     {'id': 2, 'name': 'Ivan', 'sex': 'm', 'city': 'Spb'},
        ...     {'id': 3, 'name': 'Vova','sex': 'm', 'city': 'Msc'},
        ...     {'id': 4, 'name': 'Milla','sex': 'f', 'city': 'Spb'}
        ... ]
        >>> group_by(example, ['sex'])
        {('m',): [{'id': 1, 'name': 'Arthur', 'city': 'Msc'},
        {'id': 2, 'name': 'Ivan', 'city': 'Spb'},
        {'id': 3, 'name': 'Vova', 'city': 'Msc'}],
        ('f',): [{'id': 4, 'name': 'Milla', 'city': 'Spb'}]}

        >>> group_by(example, ['city','sex'])
        {('Msc', 'm'):
            [{'id': 1, 'name': 'Arthur'}, {'id': 3, 'name': 'Vova'}],
        ('Spb', 'm'):
            [{'id': 2, 'name': 'Ivan'}],
        ('Spb', 'f'):
            [{'id': 4, 'name': 'Milla'}]}
    """
    new_data = copy.deepcopy(data)
    group_by_obj = {}
    for elem in new_data:
        agg = tuple([elem.pop(field) for field in field_names])
        if agg not in group_by_obj:
            group_by_obj[agg] = [elem]
        else:
            group_by_obj[agg].append(elem)
    return group_by_obj


def order_by(data: List[Dict], field_names: List[str],
             ascending: Union[bool, List[bool]] = True) -> List[Dict]:
    """
    Сортирует список плоских словарей по указанным полям.

    Args:
        data: Список плоских словарей для сортировки
        field_names: Список полей для сортировки (порядок важен)
        ascending: Направление сортировки. Когда True - по возрастанию. Когда
        False - по убыванию. Может быть списком, тогда направление указано для
        каждого поля.

    Returns:
        Отсортированный список словарей
    """
    new_data = copy.deepcopy(data)
    # Приводим ascending к универсальному виду
    if isinstance(ascending, bool):
        ascending = [ascending] * len(field_names)
    elif isinstance(ascending, list) and len(ascending) != len(field_names):
        raise ValueError("Длина списка ascending должна совпадать с "
                         "количеством полей")

    def sort_key(item):
        key = []
        for i, field in enumerate(field_names):
            value = item.get(field)
            if value is None:
                # Считаем None < любого значения
                key_value = (0, )
            else:
                key_value = (1, value)
            if not ascending[i]:
                key_value = (-key_value[0], key_value[1] if len(key_value) > 1
                             else None)
            key.append(key_value)

        return tuple(key)

    return sorted(new_data, key=sort_key)


def apply(data: dict, field_name: str, func: Callable, **kwargs) -> dict:
    """
    Применяет агрегацию для словаря.

    Args:
        data: Словарь
        field_name: Название поля для агрегации
        func: Функция агрегации
        **kwargs: Параметры для функции агрегации(могут отсутсвовать)

    Returns:
        Словарь формата `{key: agg}`, где `agg` - результат применения функции
        агрегации для записи с ключом `key` в исходном словаре.
    """
    new_data = copy.deepcopy(data)
    for key, value in new_data.items():
        list_of_values = []
        for obj in value:
            list_of_values.append(obj[field_name])
        final_value = func(list_of_values, **kwargs)
        new_data[key] = final_value

    return new_data
