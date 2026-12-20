# Мини парсер вакансий

text = input('Вставь текст вакансии: ').lower().strip()

if 'python' in text:
    print('✅ Есть Python')
else:
    print('❌ Нет Python')

if 'удаленка' in text or 'удаленно' in text:
    print('✅ Удаленка есть')
else:
    print('❌ Удаленки нету')

if 'без опыта' in text:
    print('✅ Можно без опыта')
else:
    print('❌ Нужен опыт')
