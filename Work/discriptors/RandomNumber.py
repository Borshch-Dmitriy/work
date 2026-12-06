from random import randint

class RandomNumber:
    def __init__(self, start, end, cache = False):
        self.start = start
        self.end = end
        self.cache = cache

    def __set_name__(self, owner, name):
        self.name = name

    def __get__(self, instance, owner):
        if instance is None:
            return self

        if not self.cache:
            return randint(self.start, self.end)

        if self.name not in instance.__dict__:
            instance.__dict__[self.name] = randint(self.start, self.end)

        return instance.__dict__[self.name]

    def __set__(self, instance, value):
        raise AttributeError('Изменение невозможно')




# INPUT DATA:

# TEST_1:
class MagicPoint:
    x = RandomNumber(1, 5)
    y = RandomNumber(1, 5)
    z = RandomNumber(1, 5)

magicpoint = MagicPoint()

print(magicpoint.x in [1, 2, 3, 4, 5])
print(magicpoint.y in [1, 2, 3, 4, 5])
print(magicpoint.z in [1, 2, 3, 4, 5])

# TEST_2:
class MagicPoint:
    x = RandomNumber(1, 5)
    y = RandomNumber(1, 5)
    z = RandomNumber(1, 5)

magicpoint = MagicPoint()

print(magicpoint.x in [6, 7, 8, 9, 10])
print(magicpoint.y in [6, 7, 8, 9, 10])
print(magicpoint.z in [6, 7, 8, 9, 10])
