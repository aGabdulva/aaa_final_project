import statistics


def top(data: list[int | str], limit: int, offset: int = 0) -> list[int | str]:
    """
    Возвращает срез списка данных с заданным ограничением и смещением.

    Args:
        data: Список значений (целые числа или строки)
        limit: Максимальное количество возвращаемых элементов
        offset: Смещение от начала списка (по умолчанию 0)

    Returns:
        Список значений из заданного диапазона [offset:offset+limit]
    """
    start = offset
    end = offset + limit

    return data[start:end]


def maximum(data: list[int | str]) -> int | str:
    """
    Возвращает максимальное значение из списка.

    Args:
        data: Список значений (целые числа или строки)

    Returns:
        Максимальное значение из списка
    """
    return max(data)


def minimum(data: list[int | str]) -> int | str:
    """
    Возвращает минимальное значение из списка.

    Args:
        data: Список значений (целые числа или строки)

    Returns:
        Минимальное значение из списка
    """
    return min(data)


def count(data: list[int | str], count_gaps: bool = False) -> int:
    """
    Args:
        data: Список значений для подсчета
        count_gaps: Если True, пустые значения учитываются в подсчете.
                   Если False (по умолчанию), пустые значения игнорируются.

    Returns:
        Количество элементов в списке
    """
    cnt = 0
    for elem in data:
        if not elem:
            # Уменьшаем на 1, так как потом увеличим на 1, что в итоге даст 0
            if not count_gaps:
                cnt -= 1
        cnt += 1

    return cnt


def total(data: list[int]) -> int:
    """
    Вычисляет сумму всех элементов в списке.

    Args:
        data: Список целых чисел

    Returns:
        Сумма всех элементов списка
    """
    return sum(data)


def avg(data: list[int | str]) -> float:
    """
    Вычисляет среднее арифметическое значение элементов списка.

    Args:
        data: Список значений (целые числа или строки, которые можно
              преобразовать в числа)

    Returns:
        Среднее арифметическое значение
    """
    return statistics.mean(data)


def med(data: list[int | str]) -> int:
    """
    Вычисляет медиану - среднее значение в отсортированном списке.

    Args:
        data: Список значений (целые числа или строки, которые можно
              преобразовать в числа)

    Returns:
        Медианное значение
    """
    return statistics.median(data)


def mod(data: list[int | str]) -> int:
    """
    Находит моду - наиболее часто встречающееся значение в списке.

    Args:
        data: Список значений (целые числа или строки)

    Returns:
        Наиболее часто встречающееся значение
    """
    return statistics.mode(data)
