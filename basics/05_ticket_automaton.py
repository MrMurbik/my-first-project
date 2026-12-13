print("Билетный автомат", end='\n\n')

while True:
    try:
        age = int(input('Сколько вам лет?: '))
        break
    except ValueError:
        print('Ошибка! Вы ввели букву, а нужно число.')

# Защита от неверного возраста (AppSec)
if age < 0 or age > 120:
    print("Ошибка: неверный возраст")
elif age < 7:
    print("Бесплатно")
elif 7 <= age <= 17:
    print("Детский билет (500 руб)")
elif 18 <= age <= 59:
    print("Взрослый билет (1000 руб)")
else:
    print("Пенсионный билет (300 руб)")
