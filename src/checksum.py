def modulo11checksum(isbnnumber: str):
    chars = [
        char.upper() for char in isbnnumber if char.isdigit() or char.upper() == "X"
    ]

    if len(chars) != 10:
        raise ValueError(f"Некорректная длина, нужно 10 символов вместо {len(chars)}")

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


if __name__ == "__main__":
    while True:
        try:
            print("\nВведите ваш номер ISBN-10 для проверки корректности")
            print("Если хотите выйти, введите -1:")
            user_input = input()
            if user_input == "-1":
                break

            if len(user_input) == 0:
                print("Ошибка, введена пустая строка")
                continue

            result = modulo11checksum(user_input)
            print("correct" if result else "incorrect")

        except ValueError as ex:
            print(f"Inccorect, ошибка: {ex}")
