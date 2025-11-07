def bin_search(xs: list[int], x: int):
    if not xs:  # Обработка случая с пустым списком
        return -1

    left, right = 0, len(xs) - 1
    while left <= right:  # Изменено с < на <= для обработки последнего элемента
        mid = (left + right) // 2
        if xs[mid] == x:
            return mid
        if xs[mid] < x:
            left = mid + 1
        else:
            right = mid - 1
    return -1
