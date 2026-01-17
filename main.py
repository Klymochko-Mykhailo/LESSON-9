# Завдання 1

class falsedenaidwords:
    def __init__(self, words):
        self.i = 0
        self.words = words

    def __iter__(self):
        return self

    def __next__(self):
        if self.i >= len(self.words):
            raise StopIteration
        word = self.words[self.i]
        self.i += 1
        return word, len(word)

words = ["word", "itstep", "lesson", "iterators"]

for word, lenght in falsedenaidwords(words):
    print(f"{word} - {lenght}")



# Завдання 2

class twogeniterator:
    def __init__(self, max_gen):
        self.i = 0
        self.max_gen = max_gen

    def __iter__(self):
        return self

    def __next__(self):
        if self.i > self.max_gen:
            raise StopIteration
        result = 2 ** self.i
        self.i += 1
        return result

for value in twogeniterator(5):
    print(value)



# Завдання 3

class threegeniterator:
    def __init__(self, max_gen):
        self.i = 0
        self.max_gen = max_gen

    def __iter__(self):
        return self

    def __next__(self):
        if self.i > self.max_gen:
            raise StopIteration
        result = 3 ** self.i
        self.i += 1
        return result

for value in threegeniterator(5):
    print(value)



# Завдання 4

import random
import string

def randomlet(count):
    for _ in range(count):
        yield random.choice(string.ascii_lowercase)

for letter in randomlet(10):
    print(letter)



# Завдання 5

def suma():
    total = 0

    def add(number):
        nonlocal total
        total += number
        return total

    return add

suma = suma()
print(suma(1))
print(suma(3))
print(suma(5))




# Завдання 6

def cadd(x):
    def add(y):
        return x + y
    return add

add_one = cadd(1)
print(add_one(5))
print(add_one(10))
