class Versioned:
    def __set_name__(self, owner, name):
        self.name = name

    def __get__(self, instance, owner):
        if instance is None:
            return self
        if self.name not in instance.__dict__:
            raise AttributeError('Атрибут не найден')
        history, idx = instance.__dict__[self.name]
        return history[idx]

    def __set__(self, instance, value):
        if self.name in instance.__dict__:
            history, _ = instance.__dict__[self.name]
            history.append(value)
        else:
            history = [value]
        instance.__dict__[self.name] = (history, len(history) - 1)

    def get_version(self, instance, version):
        history, _ = instance.__dict__[self.name]
        return history[version - 1]

    def set_version(self, instance, version):
        history, _ = instance.__dict__[self.name]
        instance.__dict__[self.name] = (history, version - 1)



# TEST_3:
class Student:
    age = Versioned()


student = Student()

student.age = 18
student.age = 19
student.age = 20

print(student.age)
Student.age.set_version(student, 1)
print(student.age)



# TEST_10:
class Student:
    age = Versioned()


student = Student()

student.age = 18
student.age = 19
Student.age.set_version(student, 1)
student.age = 20
student.age = 21

print(Student.age.get_version(student, 1))
print(Student.age.get_version(student, 2))
print(Student.age.get_version(student, 3))
print(Student.age.get_version(student, 4))
