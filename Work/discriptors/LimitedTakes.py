class LimitedTakes:

    def __init__(self, limit):
        self.limit = limit

    def __set_name__(self, owner, name):
        self.name = name

    def __get__(self, owner,obj):
        return self.name

    def __set__(self, obj, value):
        self.name = value

class Student:
    name = LimitedTakes(3)

student = Student()
student.name = 'Gwen'
student.age = 23
print(student.name)
print(student.age)
print(student.name)
print(student.name)
print(student.name)
print(student.__dict__)
