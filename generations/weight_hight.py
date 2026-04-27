import numpy

def weight_hight_generation(col4_gender):
    weight, hight = [], []

    for i in range(len(col4_gender)):
        if col4_gender[i] == "м":
            weight.append(round(numpy.random.normal(loc=70, scale=10, size=None), 2))
            hight.append(round(numpy.random.normal(loc=175, scale=10, size=None)))
        else:
            weight.append(round(numpy.random.normal(loc=60, scale=8, size=None), 2))
            hight.append(round(numpy.random.normal(loc=165, scale=10, size=None)))

    return weight, hight