from collections import UserString

class MutableString(UserString):

    def __setitem__(self, key, value):
        if isinstance(key, int):
            data = list(self.data)
            data[key] = value
            self.data = "".join(data)

    def __delitem__(self, key):
        if isinstance(key, int):
            chars = list(self.data)
            chars.pop(key)
            self.data = "".join(chars)

    def lower(self):
        self.data = str(self).lower()

    def upper(self):
        self.data = str(self).upper()

    def sort(self, key=None, reverse=False):
        res = sorted(self.data, key=key, reverse=reverse)
        self.data = ''.join(res)


# INPUT DATA:

# TEST_1:
mutablestring = MutableString('Beegeek')

mutablestring.lower()
print(mutablestring)
mutablestring.upper()
print(mutablestring)
mutablestring.sort()
print(mutablestring)

# TEST_2:
mutablestring = MutableString('beegeek')

print(mutablestring)
mutablestring[0] = 'B'
mutablestring[-4] = 'G'
print(mutablestring)

# TEST_3:
words = ['improve', 'north', 'now', 'there', 'outside', 'set', 'into', 'time', 'campaign', 'onto', 'change', 'source',
         'use', 'huge', 'specific', 'consumer', 'speak', 'card', 'century', 'late', 'focus', 'money', 'successful',
         'myself', 'available', 'rise', 'no', 'charge', 'hit', 'friend', 'cost', 'billion', 'financial', 'model',
         'decade', 'whole', 'space', 'service', 'agreement', 'home', 'represent', 'away', 'describe', 'plan', 'drop',
         'dream', 'leg', 'mouth', 'interesting', 'provide', 'indeed', 'thing', 'practice', 'miss', 'bring', 'important',
         'court', 'talk', 'true', 'conference', 'tell', 'issue', 'identify', 'hand', 'appear', 'stuff', 'run',
         'present', 'good', 'region', 'detail', 'recognize', 'international', 'behavior', 'attack', 'politics', 'great',
         'baby', 'measure', 'whether', 'yard', 'with', 'pressure', 'role', 'eight', 'man', 'she', 'four', 'them',
         'adult', 'clear', 'marriage', 'meeting', 'notice']

for word in words:
    mutablestring = MutableString(word)
    print(mutablestring, end=' ')

    mutablestring.upper()
    print(mutablestring, end=' ')

    mutablestring.sort(key=lambda char: ord(char), reverse=True)
    print(mutablestring)
