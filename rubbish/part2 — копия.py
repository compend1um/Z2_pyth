import pandas as pd
import os
from myFuncions import*
Work3Var = pd.read_excel("ishod3.xlsx")
#Пол == 'м'
#Рост >= 160
print(Work3Var, end='\n\n')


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
          "Example: => Пол == 'м' and Возраст > 25")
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
          "Example: => Пол == 'м' and Возраст > 25\n\n")

    param1  = input("=>")

    print("Впишите название парараметра для второго множества и укажите условие для него, либо 0, чтобы продолжить\n"
          "Example: => Пол == 'м' and Возраст > 25\n\n")

    param2 = input("=>")


    set1 = Work3Var.query(param1)
    set2 = Work3Var.query(param2)

    if param == "1":
        print(pd.concat([set1, set2]).drop_duplicates(), end='\n\n')
    else:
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
    condition = conditions_calc()
    dict23 = {}
#'Мебель': [(0:4, '1:Андрей Смирнов', 2:54, 3:'м', 4:63.66, 5:176,
# 6:'Старш продавец', 8:129652, 8:'Штатный сотрудник')

    for profile, tple in dict1.items():
        for key in condition:
            if key == "gender":
                if not(condition['gender'] == tple[3]): break


            elif key == 'age':
                if condition['age'][0] == 1:
                    if not(tple(2) < condition['age'][1]): break

                if condition['age'][0] == 2:
                    if not(tple(2) < conditions['age'][1]): break
                if condition['age'][0] == 3:
                    if not(conditions['age'][1][0] < tple(2) < conditions['age'][1][1]): break


            elif key == 'height':
                if condition['height'][0] == 1:
                    if not(tple(5) < condition['height'][1]): break

                if condition['height'][0] == 2:
                    if not(tple(5) < conditions['height'][1]): break
                if condition['height'][0] == 3:
                    if not(conditions['height'][1][0] < tple(5) < conditions['height'][1][1]): break



        dict23[profile] = tple


