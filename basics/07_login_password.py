print("Вход в систему", end='\n\n')

login = input('Введите логин: ')

if login == 'admin':
    password = input('Введите пароль: ')
    if password == '12345':
        print('Добро пожаловать, админ!')
    else:
        print('Неверный пароль')
else:
    print('Неверный логин')
