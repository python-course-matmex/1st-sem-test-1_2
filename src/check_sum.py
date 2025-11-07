def modulo_11_check_sum(isbn_number: str):
    if not isbn_number:  # Обработка случая пустой строки
        return False

    # Извлекаем только цифры, без других символов
    digits = [int(char) for char in isbn_number if char.isdigit()]

    # Проверяем что цифр достаточно
    if len(digits) < 2:
        return False

    check_digit = digits[-1]
    total = 0

    # Неправильно написан алгоритм
    # Веса должны уменьшаться с 10 до 1, на шаг -1
    for i in range(len(digits) - 1):
        weight = 10 - i  # Веса уменьшаются от 10 до 1
        digit = digits[i]
        total += digit * weight

    # Проверка контрольной суммы
    checksum = total % 11
    return checksum == check_digit
