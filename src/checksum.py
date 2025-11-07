def modulo_11_checksum(isbn_number: str):
    digits = isbn_number.replace("-", "").replace(" ", "")

    if len(digits) != 10:
        return False

    total = 0
    for i in range(10):
        digit = digits[i]

        if digit.upper() == "X" and i == 9:
            val = 10
        elif digit.isdigit():
            val = int(digit)
        else:
            return False
        weight = 10 - i
        total += val * weight

    return total % 11 == 0


print(modulo_11_checksum("123456789X"))
