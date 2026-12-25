# Задача: вычислить sin(x) + cos(x) + tg²(x), где x — угол в градусах.
# Сначала переводим градусы в радианы через radians().
from math import sin, cos, tan, radians

x = float(input())
r = radians(x)

print(sin(r) + cos(r) + tan(r) ** 2)
