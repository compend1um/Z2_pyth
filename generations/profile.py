import numpy

def profile_generation(profiles_list, size, p):
    return numpy.random.choice(profiles_list, size, p)