
def auto_repr(args=(), kwargs=()):
    def decorator(cls):
        def repr__(self):
            parts = [repr(getattr(self,name)) for name in tuple(args)]
            parts.extend(f"{name}='{getattr(self, name)}'" for name in tuple(kwargs))
            return f"{type(self).__name__}({', '.join(parts)})"
        cls.__repr__ = repr__

        return cls
    return decorator




# INPUT DATA:

# TEST_1:
@auto_repr(args=['x', 'y'], kwargs=['color'])
class Point:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.color = color

point = Point(1, 2, color='green')
print(point)

point.x = 10
point.y = 20
print(point)

# TEST_2:
@auto_repr(args=['name', 'surname'], kwargs=[])
class Person:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname


person = Person('Gvido', 'van Rossum')

print(person)
