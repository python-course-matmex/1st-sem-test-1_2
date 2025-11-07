def modulo11checksum(isbn_number: str):

    digits = [int(char) for char in isbn_number if char.isdigit()]

    if len(digits) < 9:
        return False

    last_char = isbn_number[-1]
    if last_char.upper() == 'X':
        check_digit = 10
    elif last_char.isdigit():
        check_digit = digits[-1]
    else:
        return False

    total = 0
    for i in range(9):
        weight = 10 - i
        digit = digits[i]
        total += digit * weight

    checksum = total + check_digit
    return checksum % 11 == 0

print("Введите номер:")
s = input()
while True:
    if modulo11checksum(s):
        print("Все верно")
    elif s == "-1":
        break
    else:
        print("Что-то не так")
    print("Введите номер:")
    s = input()



