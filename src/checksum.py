def modulo11Checksum(ISBNNumber: str):

    digits = []
    if len(ISBNNumber) == 13 and ISBNNumber.count('-') == 3:
        if ISBNNumber[1] == '-' and ISBNNumber[-2] == '-':
            for char in ISBNNumber:
                if char.isdigit():
                    digits.append(int(char))
                elif char.upper() == 'X':
                    digits.append(10)

    if len(digits) != 10:
        return False
    
    checkDigit = digits[-1]

    total = 0
    for i in range(len(digits) - 1):
        weight = 10 - i
        digit = digits[i]
        total += digit * weight

    checksum = total + checkDigit * (weight - 1)
    return checksum % 11 == 0

ISBNNumber = input("Введите исбн номер: ")
while ISBNNumber != "-1":
    result = modulo11Checksum(ISBNNumber)
    if result == 1:
        print("correct")
    else:
        print("incorrect")
    ISBNNumber = input("Введите исбн номер: ")
