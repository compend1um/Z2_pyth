import numpy

def credits_generation(loc, scale, size):
    list = []
    for x in numpy.random.normal(loc=150_000, scale=80_000, size=size):
        list.append(round(abs(x)))
    return list