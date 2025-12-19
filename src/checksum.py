def modulo11checksum(isbnnumber: str):
    chars = [
        char.upper() for char in isbnnumber if char.isdigit() or char.upper() == "X"
    ]

    if len(chars) != 10:
        return False

    total = 0
    weight = 10
    for i in range(len(chars)):
        if chars[i] == "X" and i == 9:
            total += 10
        elif chars[i] == "X" and i != 9:
            return False
        else:
            total += int(chars[i]) * weight

        weight -= 1

    return total % 11 == 0


