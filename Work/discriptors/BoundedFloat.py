class BoundedFloat: # Дискриптор (протокол доступа к атрибутам)
    def __init__(self, min_val = 0.00, max_val = 99.99):
        self.min = min_val
        self.max = max_val

    def __set_name__(self, owner, name):
        self.name = f'_{name}'

    def __get__(self, instance, owner):
        return instance.__dict__[self.name]

    def __set__(self, instance, value):
        if isinstance(value, float) and self.min <= value <= self.max:
            instance.__dict__[self.name] = value
        else:
            raise TypeError(f'{self.name} must be between {self.min} and {self.max}')




class Product:
    discount = BoundedFloat(0.0,0.9) #  Атрибут / екземпляр класса BoundedFloat (Дискриптора)
    rating = BoundedFloat(0.0,5.0)

    def __init__(self, discount, rating): # инициализация атрибутов екземпляра класса
        self.discount = discount # Присваивание атрибутов экземпляру класса
        self.rating = rating



ver1 = Product(0.8, 0.01)
ver2 = Product(0.1, 0.01)
print(ver1.discount)
ver2.discount = 0.8
print(ver2.__dict__)
