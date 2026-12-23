# Проверка уровня доступа пользователя по введённой строке.

s = input().lower().strip()

if 'admin' in s or 'доверенный' in s:
    print('ACCESS GRANTED')
elif 'гость' in s or 'временный' in s:
    print('LIMITED ACCESS')
else:
    print('ACCESS DENIED')
