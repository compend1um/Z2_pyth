import numpy

def generate_age(loc, scale, size):
    list = []
    for x in numpy.random.normal(loc=loc, scale=scale, size=size):
        list.append(round(x))
    return list