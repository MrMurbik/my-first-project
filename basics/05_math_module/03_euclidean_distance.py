# Задача: найти расстояние между двумя точками по формуле:
# ρ = sqrt((x1 - x2)^2 + (y1 - y2)^2)
import math

x1 = float(input())
y1 = float(input())
x2 = float(input())
y2 = float(input())

print(math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2))
