# Задача: площадь правильного n-угольника со стороной a.
# Формула: S = (n * a²) / (4 * tg(π / n)).
from math import pow, tan, pi

n = int(input())
a = float(input())

print((n * pow(a, 2)) / (4 * tan(pi / n)))
