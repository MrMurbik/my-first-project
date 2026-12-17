city1 = input()
city2 = input()
city3 = input()

a = min(city1, city2, city3, key=len)
b = max(city1, city2, city3, key=len)

print(f'{a}\n{b}')
