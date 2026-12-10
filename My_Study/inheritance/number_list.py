from collections import UserList


class NumberList(UserList):
    def __init__(self, iterable=None):
        if iterable is None:
            super().__init__([])
        elif isinstance(iterable, (list, tuple)) and all(
            isinstance(x, (int, float)) and not isinstance(x, bool) for x in iterable
        ):
            super().__init__(list(iterable))
        else:
            raise TypeError('Элементами экземпляра класса NumberList должны быть числа')

    def append(self, x):
        if isinstance(x, (int, float)) and not isinstance(x, bool):
            self.data.append(x)
        else:
            raise TypeError('Элементами экземпляра класса NumberList должны быть числа')

    def extend(self, other):
        if isinstance(other, (list, tuple, NumberList)) and all(
            isinstance(x, (int, float)) and not isinstance(x, bool) for x in other
        ):
            self.data.extend(other)
        else:
            raise TypeError('Элементами экземпляра класса NumberList должны быть числа')

    def insert(self, i, x):
        if isinstance(x, (int, float)) and not isinstance(x, bool):
            self.data.insert(i, x)
        else:
            raise TypeError('Элементами экземпляра класса NumberList должны быть числа')

    def __setitem__(self, i, x):
        if isinstance(x, (int, float)) and not isinstance(x, bool):
            self.data[i] = x
        else:
            raise TypeError('Элементами экземпляра класса NumberList должны быть числа')

    def __add__(self, other):
        if isinstance(other, (list, tuple, NumberList)) and all(
            isinstance(x, (int, float)) and not isinstance(x, bool) for x in other
        ):
            return NumberList(self.data + list(other))
        raise TypeError('Элементами экземпляра класса NumberList должны быть числа')

    def __radd__(self, other):
        if isinstance(other, (list, tuple, NumberList)) and all(
            isinstance(x, (int, float)) and not isinstance(x, bool) for x in other
        ):
            return NumberList(list(other) + self.data)
        raise TypeError('Элементами экземпляра класса NumberList должны быть числа')

    def __iadd__(self, other):
        self.extend(other)
        return self


# INPUT DATA:

# TEST_1:
numberlist = NumberList([1, 2])

numberlist.append(3)
numberlist.extend([4, 5])
numberlist.insert(0, 0)
print(numberlist)

# TEST_2:
numberlist = NumberList([0, 1.0])

numberlist[1] = 1
numberlist = numberlist + NumberList([2, 3])
numberlist += NumberList([4, 5])
print(numberlist)

# TEST_3:
try:
    numberlist = NumberList(['a', 'b', 'c'])
except TypeError as error:
    print(error)

# TEST_4:
numberlist = NumberList([1, 2, 3])

try:
    numberlist.append('4')
except TypeError as error:
    print(error)

# TEST_5:
numberlist = NumberList([1, 2])

try:
    numberlist += [3, '4']
except TypeError as e:
    print(e)

# TEST_6:
numberlist1 = NumberList([1, 2])

try:
    numberlist2 = numberlist1 + [3, '4']

except TypeError as e:
    print(e)

# TEST_7:
data = [1, 2, 3]
numberlist = NumberList(data)

print(numberlist)

data.extend([4, 5, 6])
print(data)
print(numberlist)
