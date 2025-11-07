def modulo11Checksum(ISBNNumber: str):

    digits = [int(char) for char in ISBNNumber if char.isdigit()]
    
    if len(digits) != 10:
            print("Цифр должно быть 10", end=' - ')
            return
    
    checkDigit = digits[-1]

    total = 0
    for i in range(len(digits) - 1):
        weight = 10 - i
        digit = digits[i]
        total += digit * weight

    checksum = total + checkDigit
    return checksum % 11 == 0
    
    
num = input()

while num != "-1":
        res = modulo11Checksum(num)
        
        if res:
                print("correct")
                
        else:
                print("incorrect")
        
        num = input()
