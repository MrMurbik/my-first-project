# Задача: по радиусу R вычислить площадь круга и длину окружности.
# Формулы: S = πR², C = 2πR.
import math

R = float(input())

S = math.pi * math.pow(R, 2)  # площадь
C = 2 * math.pi * R               # длина окружности

print(f'{S}\n{C}')
