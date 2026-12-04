class NonNegativeInteger:
    def __init__(self, name, default=None):
        self.name = name
        self.default = default

    def __get__(self, obj, cls):
        if obj is None:
            return self
        if self.name in obj.__dict__:
            return obj.__dict__[self.name]
        if self.default is not None:
            return self.default
        raise AttributeError("Атрибут не найден")

    def __set__(self, obj, value):
        if not isinstance(value,int) or value < 0:
            raise ValueError(f'Некорректное значение')
        else:
            obj.__dict__[self.name] = value


class Student:
    score = NonNegativeInteger('score')

student = Student()

try:
    student.score = -90
except ValueError as e:
    print(e)
