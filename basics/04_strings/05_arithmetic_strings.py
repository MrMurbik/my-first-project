# Задача: проверить, можно ли из длин трёх строк составить арифметическую прогрессию.

a = input()
b = input()
c = input()

if len(a) >= len(b) and len(a) >= len(c):
    longest = a
elif len(b) >= len(a) and len(b) >= len(c):
    longest = b
else:
    longest = c

if len(a) <= len(b) and len(a) <= len(c):
    shortest = a
elif len(b) <= len(a) and len(b) <= len(c):
    shortest = b
else:
    shortest = c

if a != longest and a != shortest:
    middle = a
elif b != longest and b != shortest:
    middle = b
else:
    middle = c

if len(longest) - len(middle) == len(middle) - len(shortest):
    print('YES')
else:
    print('NO')
