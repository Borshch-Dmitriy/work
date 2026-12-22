import re
class AttributesMixin:
    """Mixin class"""
    def get_public_attributes(self):
        result = []
        for key, value in self.__dict__.items():
            if not key.startswith('_'):
                result.append((key, value))
        return result


    def get_protected_attributes(self):
        result = []

        pattern = r'(?<![_\w])_(?!_)[a-zA-Z0-9]+(?:_(?!_)[a-zA-Z0-9]+)*(?![_\w])'
        for key , value  in self.__dict__.items():
            if re.match(pattern, key):
                result.append((key, value))
        return result


# INPUT DATA:

# TEST_1:
class Cat(AttributesMixin):
    def __init__(self, name, age, breed):
        self.name = name
        self.age = age
        self._breed = breed


cat = Cat('Кемаль', 6, 'Британский')
print(cat.get_public_attributes())
print(cat.get_protected_attributes())


# TEST_2:
class BankAccount(AttributesMixin):
    def __init__(self, account_number, balance):
        self._account_number = account_number
        self.__balance = balance


bank_account = BankAccount(245980, 1000)
print(bank_account.get_public_attributes())
print(bank_account.get_protected_attributes())

