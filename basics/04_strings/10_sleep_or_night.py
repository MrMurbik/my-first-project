# Проверка наличия слов «ночь» или «спать» в строке.

s = input().lower().strip()

if 'ночь' in s or 'спать' in s:
    print('YES')
else:
    print('NO')
