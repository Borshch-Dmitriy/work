class BoundedValue: # Класс дескриптора (протокол доступа к атрибутам)
    def __init__(self,expected_type,min_val,max_val):
        self.expected_type = expected_type
        self.min_val = min_val
        self.max_val = max_val

    def __set_name__(self, owner, name):
        self.name = f'_{name}'

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return instance.__dict__[self.name]

    def __set__(self, instance, value):
        if not isinstance(value, self.expected_type) or isinstance(value, bool):
            raise TypeError(f'Balance must be int')
        elif self.min_val <= value <= self.max_val:
            instance.__dict__[self.name] = value
        else:
            raise ValueError(f'Balance must be between {self.min_val} and {self.max_val}')
    def __delete__(self, instance):
        raise AttributeError(f"Cannot delete {self.name}")



class BankAccount:
    balance = BoundedValue(int,0,1000000)
    overdraft_limit = BoundedValue(int, 0, 50_000)
    def __init__(self, balance, overdraft_limit):
        self.balance = balance
        self.overdraft_limit = overdraft_limit


acc = BankAccount(1000, 5000)
print(acc.balance)
acc.overdraft_limit = 500
print(acc.overdraft_limit)
acc.balance = 5000
print(acc.balance)
print(BankAccount.balance)
