class AdvancedList(list):

    def join(self, symbol=' '):
        return symbol.join(str(x) for x in self)

    def map(self,func):
        self[:] = AdvancedList(map(func,self))
        return self

    def filter(self,func):
        self[:] = AdvancedList(filter(func,self))


# INPUT DATA:

# TEST_1:
advancedlist = AdvancedList([1, 2, 3, 4, 5])

print(advancedlist.join())
print(advancedlist.join('-'))

# TEST_2:
advancedlist = AdvancedList([1, 2, 3, 4, 5])

advancedlist.map(lambda x: -x)

print(advancedlist)

# TEST_3:
advancedlist = AdvancedList([1, 2, 3, 4, 5])

advancedlist.filter(lambda x: x % 2 == 0)

print(advancedlist)

# TEST_4:
advancedlist = AdvancedList([0, 1, 2, '', 3, (), 4, 5, False, {}])
id1 = id(advancedlist)

advancedlist.filter(bool)
id2 = id(advancedlist)

print(advancedlist)
print(id1 == id2)
