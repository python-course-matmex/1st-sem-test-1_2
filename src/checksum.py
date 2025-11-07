def modulo11Checksum(ISBNNumber: str):
    digits = [int(char) for char in ISBNNumber if char.isdigit()]
    if ISBNNumber[-1] == 'x' or ISBNNumber[-1] == 'X':
        digits += [10]
    total = 0
    if len(digits) != 10:
        print("incorrect input, should be 10 numbers")
        return False
    for i in range(10):
        weight = 10 - i
        digit = digits[i]
        total += digit * weight
    if total % 11 == 0:
        print("correct")
        return True
    else:
        print("incorrect")
        return False

isbnnum = input('input your number: ')
while isbnnum != '-1':
    modulo11Checksum(isbnnum)
    isbnnum = input('input your number: ')





