import numpy

def level_generation(level_list, size, p):
    return numpy.random.choice(level_list, size, p)