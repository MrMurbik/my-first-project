n = int(input())

a = n // 100
b = (n // 10) % 10
c = n % 10

d1 = max(a, b, c)
d2 = min(a, b, c)
d3 = a + b + c - d1 - d2

if d1 - d2 == d3:
    print('Число интересное')
else:
    print('Число неинтересное')
