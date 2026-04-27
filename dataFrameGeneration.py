import numpy
import pandas as pd

import generations
from people import*


#Сотрудники магазина
n = 30

col3_age = generations.generate_age(40, 10, n)

col4_gender = generations.generate_gender(n, 0.5)

col5_weight, col6_hight = generations.weight_hight_generation(col4_gender)

col9 = generations.credits_generation(150_000, 80_000, n)

col7 = generations.profile_generation(["продовольствие", "Одежда", "Электроника",
    "Стройматериалы", "Мебель"], n, [0.5, 0.1, 0.2, 0.15, 0.05])

col8 = generations.level_generation(
    ["Продавец", "Старш продавец", "Зав секции"],
    n, [0.6, 0.35, 0.05])


col10 = generations.col10_generation(
    ["Сотрудник месяца", "Штатный сотрудник"], n, [0.3, 0.7]
)


col2_fio = []
for i in range(n):
    if col4_gender[i] == "м":
        col2_fio.append(boys[i])
    else:
        col2_fio.append(girls[i])

data = {
    "N": [int(x) for x in range(1, n+1)],
    "ФИО": col2_fio,
    "ДР": col3_age,
    "Пол": col4_gender,
    "Вес": col5_weight,
    "Рост": col6_hight,
    "Профиль": col7,
    "Уровень": col8,
    "Закредитованность": col9,
    "Статус": col10
}

DataFrame = pd.DataFrame(data)
DataFrame.to_excel("ishod3.xlsx", index=False)
DataFrame.to_csv("ishod3.csv", index=False)