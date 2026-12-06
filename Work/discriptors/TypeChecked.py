class TypeChecked:

    def __init__(self, *args):
        self.data = args

    def __set_name__(self, owner, name):
        self.name = f"{name}"

    def __get__(self, instance, owner):
        if instance is None:
            return self
        if self.name in instance.__dict__:
            return instance.__dict__[self.name]
        else:
            raise AttributeError('Атрибут не найден')

    def __set__(self, instance, value):
        if isinstance(value, self.data):
            instance.__dict__[self.name] = value
        else:
            raise TypeError('Некорректное значение')



# TEST_6:
class Student:
    name = TypeChecked(str)

print(Student.name.__class__)
