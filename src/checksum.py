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


if __name__ == "__main__":
    while True:
        isbn_string = input("Введите номер(-1 выход): ")
        if isbn_string == "-1":
            break
        if modulo_11_checksum(isbn_string):
            print("Корректен")
        else:
            print("Не корректен")
