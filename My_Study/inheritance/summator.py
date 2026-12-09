class Summator:
    deg = None
    def to_n(self, x):
        return x
    def total(self, n):
        if self.deg:
            return sum(x ** self.deg for x in range(n + 1))
        else:
            return sum(self.to_n(x) for x in range(n+1))

class SquareSummator(Summator):
   def to_n(self, x):
       return x ** 2

class QubeSummator(Summator):
    def to_n(self, x):
        return x ** 3

class CustomSummator(Summator):
    def __init__(self,deg):
        self.deg = deg




summator1 = Summator()
summator2 = CustomSummator(2)
summator3 = CustomSummator(3)

print(summator1.total(3))    # 1 + 2 + 3
print(summator2.total(3))    # 1 + 4 + 9
print(summator3.total(3))    # 1 + 8 + 27
