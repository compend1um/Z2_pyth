
#import part2

# "1. По полу\n2. Возрасту\n3. Росту\n4. Весу\n5. Профилю\n6. Уровню\n7.Закредитованности\n"
#         "8. Статусу работника\n0. Покинуть задание\n"
""" 1 <
2 >
3 < <


print("\nфильтр: возраст\n"
          "1. меньше чем ...\n"
          "2. больше чем ...\n"
          "3. больше чем ..., но меньше чем ...\n")

select = input('выберите =>')
if select == 1:
    conditions['age'] = [1, int(input("введите значение => "))]
elif select == 2:
    conditions['age'] = [2, int(input("введите значение => "))]
elif select == 3:
    conditions['age'] = [3, [int(input("введите нижнюю границу => ")), input("введите верхнюю границу => ")]]

"""

def conditions_calc():

    conditions = {}
    print('фильтр: пол\n'
          '1. по мужчинам\n'
          '2. по женщинам\n'
          '3. не фильтровать')
    select = int(input('выберите =>'))
    if select == 1:
        conditions['gender'] = 'b'
    elif select == 2:
        conditions['gender'] = 'g'



    print("\nфильтр: возраст\n"
          "1. меньше чем ...\n"
          "2. больше чем ...\n"
          "3. больше чем ..., но меньше чем ...\n"
          "4. не фильтровать по этому параметру.\n")

    select = int(input('выберите =>'))
    if select == 1:
        conditions['age'] = [1, int(input("введите значение => "))]
    elif select == 2:
        conditions['age'] = [2, int(input("введите значение => "))]
    elif select == 3:
        conditions['age'] = [3, [int(input("введите нижнюю границу => ")), input("введите верхнюю границу => ")]]


    print("\nфильтр: рост\n"
          "1. меньше чем ...\n"
          "2. больше чем ...\n"
          "3. больше чем ..., но меньше чем ...\n"
          "4. не фильтровать по этому параметру.\n")

    select = int(input('выберите =>'))
    if select == 1:
        conditions['height'] = [1, int(input("введите значение => "))]
    elif select == 2:
        conditions['height'] = [2, int(input("введите значение => "))]
    elif select == 3:
        conditions['height'] = [3, [int(input("введите нижнюю границу => ")), input("введите верхнюю границу => ")]]


    print("\nфильтр: вес\n"
          "1. меньше чем ...\n"
          "2. больше чем ...\n"
          "3. больше чем ..., но меньше чем ...\n"
          "4. не фильтровать по этому параметру.\n")

    select = int(input('выберите =>'))
    if select == 1:
        conditions['age'] = [1, int(input("введите значение => "))]
    elif select == 2:
        conditions['age'] = [2, int(input("введите значение => "))]
    elif select == 3:
        conditions['age'] = [3, [int(input("введите нижнюю границу => ")), input("введите верхнюю границу => ")]]


    print("\nфильтр: профиль\n" # "продовольствие", "Одежда", "Электроника", "Стройматериалы", "Мебель"
          "1. продовольствие\n"
          "2. Одежда\n"
          "3. Электроника\n"
          "4. Стройматериалы\n"
          "5. Мебель\n"
          "6. не фильтровать по этому критерию\n")

    select = (input('укажите фильтры через пробел =>'))
    if select != '6':
        conditions['profile'] = []
        profiles_list = ["продовольствие", "Одежда", "Электроника", "Стройматериалы", "Мебель"]
        for i in [int(x) for x in select.split()]:
            conditions['profile'].append(profiles_list[i-1])


    print("\nфильтр: уровень\n"  # "Продавец", "Старш продавец", "Зав секции"
          "1. Продавец\n"
          "2. Старш продавец\n"
          "3. Зав секции\n" 
          "4. не фильтровать по этому критерию")

    select = input('укажите фильтры через пробел =>')
    if select != "4":
        conditions['level'] = []
        profiles_list = ["Продавец", "Старш продавец", "Зав секции"]
        for i in [int(x) for x in select.split()]:
            conditions['level'].append(profiles_list[i-1])


    print("\nфильтр: закредитованность\n"
          "1. меньше чем ...\n"
          "2. больше чем ...\n"
          "3. больше чем ..., но меньше чем ...\n"
          "4. не фильтровать по этому параметру\n")

    select = int(input('выберите =>'))
    if select == 1:
        conditions['credits'] = [1, int(input("введите значение => "))]
    elif select == 2:
        conditions['credits'] = [2, int(input("введите значение => "))]
    elif select == 3:
        conditions['credits'] = [3, [int(input("введите нижнюю границу => ")), input("введите верхнюю границу => ")]]


    print("\nфильтр: статус работника\n"  # Сотрудник месяца", "Штатный сотрудник"
          "1. Сотрудник месяца\n"
          "2. Штатный сотрудник\n"
          "3. не фильтровать по этому критерию")

    select = input('укажите фильтры через пробел =>')
    if select != "3":
        conditions['status'] = []
        profiles_list = ["Сотрудник месяца", "Штатный сотрудник"]
        for i in [int(x) for x in select.split()]:
            conditions['status'].append(profiles_list[i-1])


    return conditions