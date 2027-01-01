# Три попытки ввести пароль: for, break и else у цикла
# Пароль в коде только для учебного примера

PASSWORD = "python"

for attempt in range(3):
    if input("Пароль: ") == PASSWORD:
        print("Вход")
        break
else:
    print("Доступ закрыт")
