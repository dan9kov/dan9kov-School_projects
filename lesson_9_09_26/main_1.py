def convert_to(number, base):
    digits = "0123456789abcdefghijklmnopqrstuvwxyz"
    if base > len(digits):
        raise ValueError(f"Основание {base} недопустимо. Максимум — {len(digits)}")
    
    result = ""
    while number > 0:
        result = digits[number % base] + result
        number //= base
    return result

x = int(input())
s = convert_to(3 * 7 ** (x + 1) + 13 * 7 ** (x + 2) + 31 * 7 ** (3 * x) + 7 ** (2 * x), 7)
print(s)
sm = 0
for i in s:
    sm += int(i)
if (sm == 18):
    print("njsdfgjlndgfa")