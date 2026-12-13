print("Внимание, Светофор!", end='\n\n')

color = input('Какой цвет светофора?: ')
color = color.lower()  # Делаем все буквы маленькими для удобства

if color == 'зеленый':
    print('Иди!')
elif color == 'желтый' or color == 'жёлтый':
    print('Приготовься!')
elif color == 'красный':
    print('Стой!')
else:
    print('Ошибка! Такого цвета нет.')
