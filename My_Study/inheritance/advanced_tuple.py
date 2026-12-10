class AdvancedTuple(tuple):

    def __add__(self, other):
        try:
            return AdvancedTuple(list(self)+list(other))
        except TypeError:
            raise TypeError(f"unsupported operand type(s) for +: 'AdvancedTuple' and '{type(other).__name__}'")
    def __radd__(self, other):
        try:
            return AdvancedTuple(list(other)+list(self))
        except TypeError:
            raise TypeError(f"unsupported operand type(s) for +=: 'AdvancedTuple' and '{type(other).__name__}'")
    def __iadd__(self, other):
        try:
            return AdvancedTuple(list(self)+list(other))
        except TypeError:
            raise TypeError(f"unsupported operand type(s) for +=: 'AdvancedTuple' and '{type(other).__name__}'")


# INPUT DATA:

# TEST_1:
advancedtuple = AdvancedTuple([1, 2, 3])

print(advancedtuple + (4, 5))
print(advancedtuple + [4, 5])
print({'a': 1, 'b': 2} + advancedtuple)

# TEST_2:
advancedtuple = AdvancedTuple([1, 2, 3])

advancedtuple += [4, 5]
advancedtuple += iter([6, 7, 8])
print(advancedtuple)
print(type(advancedtuple))
