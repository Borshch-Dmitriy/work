from collections import UserList

class DefaultList(UserList):
    def __init__(self, iterable = None, default = None):
        if iterable is None:
            iterable = []
        self.default = default
        self.iterable = iterable
        super().__init__(iterable)


    def __getitem__(self, i):
        try:
            return self.data[i]
        except IndexError:
            return self.default

defaultlist = DefaultList([1, 2, 3], 0)

defaultlist = DefaultList([1, 2, 3])

print(defaultlist[0])
print(defaultlist[-1])
print(defaultlist[100])
print(defaultlist[-100])
