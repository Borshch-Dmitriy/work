import keyword
class NonKeyword:
    def __init__(self, name):
        self.name = name

    def __get__(self, obj, cls):
        if obj is None:
            return self
        if self.name not in obj.__dict__:
            raise AttributeError('Атрибут не найден')
        return obj.__dict__[self.name]

    def __set__(self, obj, value):
        if isinstance(value, str) and keyword.iskeyword(value):
            raise ValueError('Некорректное значение')
        obj.__dict__[self.name] = value

class Student:
    name = NonKeyword('name')

student = Student()
student.name = 'Peter'

try:
    student.name = 'class'
except ValueError as e:
    print(e)
