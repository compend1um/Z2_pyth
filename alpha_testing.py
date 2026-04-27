import numpy as np
from generations import*


def test_age():
    data = generate_age(40, 10, 10000)
    print("\nТЕСТ ВОЗРАСТА:")
    print("Среднее:", round(np.mean(data), 2))
    print("Стандартное отклонение:", round(np.std(data), 2))


def test_gender():
    data = generate_gender(10000, 0.5)
    cnt = 0
    for x in data:
        if x == 'м':
            cnt += 1

    male_ratio = cnt / len(data)

    print("\nТЕСТ ПОЛА:")
    print("Доля мужчин:", round(male_ratio, 3))
    print("Доля женщин:", round(1 - male_ratio, 3))


def test_weight_height():
    genders = generate_gender(10000, 0.5)
    weights, heights = weight_hight_generation(genders)

    male_weights = [w for w, g in zip(weights, genders) if g == "м"]
    female_weights = [w for w, g in zip(weights, genders) if g == "ж"]

    male_heights = [h for h, g in zip(heights, genders) if g == "м"]
    female_heights = [h for h, g in zip(heights, genders) if g == "ж"]

    print("\nТЕСТ ВЕСА И РОСТА:")

    print("\nМужчины:")
    print("Вес среднее:", round(np.mean(male_weights), 2))
    print("Рост среднее:", round(np.mean(male_heights), 2))

    print("\nЖенщины:")
    print("Вес среднее:", round(np.mean(female_weights), 2))
    print("Рост среднее:", round(np.mean(female_heights), 2))


def test_profile():
    data = profile_generation(["продовольствие", "Одежда", "Электроника",
    "Стройматериалы", "Мебель"], 10000, [0.5, 0.1, 0.2, 0.15, 0.05])

    print("\nТЕСТ ПРОФИЛЯ:")
    unique, counts = np.unique(data, return_counts=True)

    for u, c in zip(unique, counts):
        print(u, ":", round(c / len(data), 3))


def test_level():
    data = level_generation(["Продавец", "Старш продавец", "Зав секции"],
                            10000, [0.6, 0.35, 0.05])

    print("\nТЕСТ УРОВНЯ:")
    unique, counts = np.unique(data, return_counts=True)

    for u, c in zip(unique, counts):
        print(u, ":", round(c / len(data), 3))


def test_col10():
    data = col10_generation(["Сотрудник месяца", "Штатный сотрудник"],
                            10000, [0.3, 0.7])

    print("\n=== ТЕСТ СТАТУС РАБОТНИКА:")
    unique, counts = np.unique(data, return_counts=True)

    for u, c in zip(unique, counts):
        print(u, ":", round(c / len(data), 3))


def test_credit():
    data = credits_generation(150_000, 80_000, 10000)

    print("\nТЕСТ ЗАКРЕДИТОВАННОСТИ:")
    print("Среднее:", round(np.mean(data), 2))
    print("Стандартное отклонение:", round(np.std(data), 2))



test_age()
test_gender()
test_weight_height()
test_profile()
test_level()
test_col10()
test_credit()

