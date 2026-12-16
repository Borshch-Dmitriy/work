class Shape:

    __slots__ = ('color', 'name', 'area')

    def __init__(self,name, color, area):
        self.color = color
        self.name = name
        self.area = area

    def __str__(self):
        return f'{self.color} {self.name} ({self.area})'

    def __eq__(self, other):
        if isinstance(other, Shape):
            return self.area == other.area
        return NotImplemented

    def __ge__(self, other):
        if isinstance(other, Shape):
            return self.area >= other.area
        return NotImplemented
    def __gt__(self, other):
        if isinstance(other, Shape):
            return self.area > other.area
        return NotImplemented
    def __le__(self, other):
        if isinstance(other, Shape):
            return self.area <= other.area
        return NotImplemented
    def __lt__(self, other):
        if isinstance(other, Shape):
            return self.area < other.area
        return NotImplemented
    def __ne__(self, other):
        if isinstance(other, Shape):
            return self.area != other.area
        return NotImplemented



shape = Shape('triangle', 'red', 12)

try:
    shape.perimeter = 9
except AttributeError:
    print('Error')
