class ValueDict(dict):

    def key_of(self, value):
        for key, val in self.items():
            if val == value:
                return key
        return None

    def keys_of(self, value):
        return list(y for y,x in self.items() if x == value)

# INPUT DATA:

# TEST_1:
valuedict = ValueDict({'apple': 1, 'banana': 2, 'orange': 2})

print(valuedict.key_of(2))
print(*valuedict.keys_of(2))

# TEST_2:
countries = {'Monaco': 'Monaco', 'Iceland': 'Reykjavik', 'Kenya': 'Nairobi', 'Kazakhstan': 'Nur-Sultan',
             'Mali': 'Bamako', 'Colombia': 'Bogota', 'Finland': 'Helsinki', 'Costa Rica': 'San Jose',
             'Cuba': 'Havana', 'France': 'Paris', 'Gabon': 'Libreville', 'Liberia': 'Monrovia',
             'Angola': 'Luanda', 'India': 'New Delhi', 'Canada': 'Ottawa', 'Australia': 'Canberra'}

valuedict = ValueDict(countries)

print(valuedict.key_of('Moscow'))
print(*valuedict.keys_of('Washington'))

# TEST_3:
valuedict = ValueDict({})

print(valuedict.key_of(12))
print(*valuedict.keys_of(33))
