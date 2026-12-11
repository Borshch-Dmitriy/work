from copy import deepcopy
class FieldTracker:
    fields = ('x', 'y', 'z')
    def __init__(self):
        self.cache_dict = {self.fields[0]: self.x, self.fields[1]: self.y,self.fields[2]:self.z}
        self.start_dict = deepcopy(self.cache_dict)
        self.changed_dict = {}
        print(self.cache_dict)

    def base(self,name):
        return self.cache_dict[name]

    def has_changed(self,name):
        if self.cache_dict[name] == self.start_dict[name]:
            return True
        else:
            return False

    def changed(self):
        return self.changed_dict

    def save(self):
        pass

class Point(FieldTracker):
    fields = ('x', 'y', 'z')

    def __init__(self, x, y, z):
        self.x, self.y, self.z = x, y, z
        super().__init__()

point = Point(1, 2, 3)
point.x = 0
point.z = 4
point.save()

print(point.base('x'))
print(point.base('z'))
print(point.has_changed('x'))
print(point.has_changed('z'))
print(point.changed())
