class NonNegativeInt:
    def __set_name__(self, owner, name):
        self.name = f'_{name}'

    def __get__(self, instance, owner):
        if instance is None:
            return self
        else:
            return instance.__dict__.get(self.name, 0)

    def __set__(self, instance, value):
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError("Value must be a positive integer")
        if value < 0:
            raise ValueError("Value cannot be less than 0")
        else:
            instance.__dict__[self.name] = value

    def __delete__(self, instance):
        raise AttributeError("Can't delete attribute")


class CreditCard:
    credit_limit = NonNegativeInt()
    debt = NonNegativeInt()
    def __init__(self, credit_limit, debt = 0):
        if credit_limit < debt:
            raise ValueError("Credit limit cannot be less than debt limit")
        else:
            self.credit_limit = credit_limit
        if debt > self.credit_limit:
            raise ValueError("Credit card debt must be less than credit card limit")
        else:
            self.debt = debt
    def spend(self, amount):
        if isinstance(amount, int) and not isinstance(amount, bool) and amount > 0:
            if self.debt + amount > self.credit_limit:
                raise TypeError("Debt cannot be greater than credit limit")
            else:
                self.debt += amount
        else:
            raise ValueError("Credit card amount must be a positive integer")


card = CreditCard(10_000, 2_000)
print(card.credit_limit)
print(card.debt)
card.spend(3_000)
print(card.debt)
card.spend(4_000)
print(CreditCard.debt)
