def modulo_11_checksum(isbn_number: str):
    digits = isbn_number.replace("-", "").replace(" ", "")

    if len(digits) != 10:
        return False

    check_digit = digits[-1]

    total = 0
    for i in range(10):
        digit = digits[i]
        weight = 10 - i
        total += digit * weight

    checksum = total + check_digit
    return checksum % 11 == 0
