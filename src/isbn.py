from src.checksum import modulo11checksum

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