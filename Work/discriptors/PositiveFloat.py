class PositiveFloat:
    def __set_name__(self, owner, name):
        self.private_name = f'_{name}'
    def __get__(self, instance, owner):
        return instance.__dict__[self.private_name]
    def __set__(self, instance, value):
        if isinstance(value, float) and value > 0:
            instance.__dict__[self.private_name] = value
        else:
            raise ValueError('Ошибка')

class Order:
    weight = PositiveFloat()
    def __init__(self, weight):
        self.weight = weight


var1 = Order(10.5)
print(var1.weight)
print(var1.__dict__)
var2 = Order(20)
print(var2.weight)
print(var2.__dict__)

