def modulo11Checksum(ISBNNumber: str):

    assert len(ISBNNumber) == 10, "Invalid lenght"

    digits = [int(char) for char in ISBNNumber if char.isdigit()]

    assert (len(digits) == 9 and ISBNNumber[-1] == "X") or len(digits) == 10, "Letters in number"

    if ISBNNumber[-1] == "X":
        digits += 1
        checkDigit = 10
    else:
        checkDigit = digits[-1]

    total = 0
    for i in range(len(digits) - 1):
        weight = 10 - i
        digit = digits[i]
        total += digit * weight

    checksum = total + checkDigit
    return checksum % 11 == 0

if __name__ == "__main__":
    while True:
        ISBN = input("Enter ISBN: ")
        if ISBN == "-1":
            break
        try:
            result = modulo11Checksum(ISBN)
            if result:
                print("Correct")
            else:
                print("Incorrect")
        except Exception as e:
            print(f"{type(e).__name__}: {e}")