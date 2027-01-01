# Сумма цифр числа: while, % и //, без строк

n = abs(int(input("Число: ")))
total = 0

while n > 0:
    total += n % 10  # последняя цифра
    n //= 10         # отбросить последнюю цифру

print(total)
