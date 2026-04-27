import pandas as pd
import openpyxl


Work3Var = pd.read_excel("ishod3.xlsx")
print(Work3Var, end='\n\n')

#Пол == 'м'
#Рост >= 160


# Сортировать строки таблицы ( data Frame) по возрастанию и убыванию в выбранных столбцах.
while True:
    print("Сортировать строки таблицы ( data Frame) по возрастанию и убыванию в выбранных столбцах.\n\n"
          "Укажите название столбца для сортировки, либо 0, чтобы перейти к следующему пункту\n")
    select = input("=> ")
    if select == "0": break

    key = True if input("сортировать по возрастанию?(Да/Нет)") == "y" else False

    print(Work3Var.sort_values(by=select, ascending=key), end="\n\n")


# Фильтровать серии по признакам, входящим в выражения как данного признака, так и других.
while True:
    print("Фильтровать серии по признакам, входящим в выражения как данного признака, так и других.\n\n"
          "Впишите название парараметра и укажите условие для него, либо 0, чтобы продолжить\n"
          "Example: => Пол == 'м' and ДР > 25")
    param = input("=>")
    if param == "0": break

    print(Work3Var.query(param), end='\n\n')


# Формировать множества по усмотрению студента и демонстрировать операцию с ними
while True:
    print("Формировать множества по усмотрению студента и демонстрировать операцию с ними.\n\n"
          "1. Объединение множеств\n"
          "2. Пересечение множеств\n"
          "0. Покинуть задание\n\n")

    param = input("Select option => ")
    if param == "0": break

    print("Впишите название парараметра для первого множества и укажите условие для него, либо 0, чтобы продолжить\n"
          "Example: => Пол == 'м' and ДР > 25\n\n")

    param1  = input("=>")

    print("Впишите название парараметра для второго множества и укажите условие для него, либо 0, чтобы продолжить\n"
          "Example: => Пол == 'м' and ДР > 25\n\n")

    param2 = input("=>")


    set1 = Work3Var.query(param1)
    set2 = Work3Var.query(param2)

    if param == "1": # Объединение множеств
        print(pd.concat([set1, set2]).drop_duplicates(), end='\n\n')
    else: # Пересечение множеств
        print(set1[set1.index.isin(set2.index)], end='\n\n')


# 2.2 Сформировать новые словари
# С ключами из качественных признаков соответствующих атрибутов и
# значениями, включающими кортежи из остальных серий

print("Задание 2.2.1\n\n")

dict1 = {}
for profile, group in Work3Var.groupby('Профиль'):
    # Из каждой строки группы берём все остальные столбцы, кроме profile
    other_cols = [col for col in Work3Var.columns if col != 'Профиль']
    tuples_list = [tuple(row[other_cols]) for _, row in group.iterrows()]
    dict1[profile] = tuples_list

print(dict1)


#С ключами из кортежей с 2 качественными признаками соответствующих
# серий и значениями, включающими кортежи из остальных серий

print("Задание 2.2.2\n\n")

dict2 = {}
for (profile, level), group in Work3Var.groupby(['Профиль', 'Уровень']):
    other_cols = [col for col in Work3Var.columns if col not in ['Профиль', 'Уровень']]
    tuples_list = [tuple(row[other_cols]) for _, row in group.iterrows()]
    dict2[(profile, level)] = tuples_list

print(dict2)

# Фильтровать словари по ограничениям с качественными и количественными признаками в кортежах значений, в
# том числе используя их комбинации

print("Задание 2.3\n\n")



while True:
    print("\nФильтрация словаря\n"
          "1. Первый словарь\n"
          "2. Второй словарь\n"
          "0. Покинуть задание\n")

    choice1 = input("Select => ")

    if choice1 == "0":
        break

    if choice1 == "1":
        base_dict = dict1
    elif choice1 == "2":
        base_dict = dict2

    current_dict = base_dict

    while True:
        print("\nТекущий словарь:\n")
        print(current_dict, "\n")

        print("1. Пол\n"
              "2. Возраст\n"
              "3. Рост\n"
              "4. Вес\n"
              "5. Профиль\n"
              "6. Уровень\n"
              "7. Статус работника\n"
              "8. Закредитованность\n"
              "9. ФИО\n"
              "0. Вернуться назад\n")

        choice = input("Select => ")

        if choice == "0":
            break

        if choice == "1":
            pol = input("Введите пол (м/ж)=> ")
        elif choice in ["2", "3", "4", "8"]:
            print("1 - Больше\n2 - Меньше")
            znak = input("Select => ")
            value = int(input("Введите значение=> "))

        elif choice == "5":
            profile = input("Введите профиль=> ")

        elif choice == "6":
            level = input("Введите уровень=> ")

        elif choice == "7":
            status = input("Статус работника=> ")

        elif choice == "9":
            fio = input("Введите ФИО (или часть)=> ").lower()


        filtered_dict = {}

        for key, values in current_dict.items():
            new_list = []

            for item in values:
                if choice == "1":
                    if item[3] == pol:
                        new_list.append(item)

                elif choice == "2":
                    age_val = int(item[2])
                    if znak == "1" and age_val > value:
                        new_list.append(item)
                    elif znak == "2" and age_val < value:
                        new_list.append(item)

                elif choice == "3":
                    height_val = int(item[4])
                    if znak == "1" and height_val > value:
                        new_list.append(item)
                    elif znak == "2" and height_val < value:
                        new_list.append(item)

                elif choice == "4":
                    weight_val = int(item[5])
                    if znak == "1" and weight_val > value:
                        new_list.append(item)
                    elif znak == "2" and weight_val < value:
                        new_list.append(item)

                elif choice == "5":
                    if key == profile:
                        new_list.append(item)

                elif choice == "6":
                    if level == item[6]:
                        new_list.append(item)

                elif choice == "8":
                    if znak == "1" and int(item[7]) > value:
                        new_list.append(item)
                    elif znak == "2" and int(item[7]) < value:
                        new_list.append(item)

                elif choice == "7":
                    if item[8].lower() == status:
                        new_list.append(item)

                elif choice == "9":
                    if fio in item[1].lower():
                        new_list.append(item)

            if new_list:
                filtered_dict[key] = new_list

        print("\nРезультат:\n")
        print(filtered_dict, "\n")

        current_dict = filtered_dict

        print("Ваше действие далее:\n"
              "1. Продолжить фильтрацию\n"
              "2. Сбросить фильтр\n"
              "0. Выйти\n")

        choice2 = input("Select => ")

        if choice2 == "1":
            continue

        elif choice2 == "2":
            current_dict = base_dict

        elif choice2 == "0":
            break
