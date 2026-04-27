import numpy

def generate_gender(size, boys_chance):
    return numpy.random.choice(["м", "ж"], size=size, p=[boys_chance, 1-boys_chance])