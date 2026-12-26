from dataclasses import dataclass
@dataclass
class Testpaper:
    name: str
    marks: list
    percent: str

class Student:
    def __init__(self):
        self._result = {}

    def take_test(self, paper: Testpaper, choices: list):
        result = round((100 / len(choices)) * len(set(choices) & set(paper.marks)))
        if result >= int(paper.percent[:-1]):
            self._result[paper.name] = f"Passed! ({result}%)"
        else:
            self._result[paper.name] = f"Failed! ({result}%)"

    @property
    def tests_taken(self)-> dict[str, str]:
        if not  self._result:
            return 'No tests taken'
        return self._result



# INPUT DATA:

# TEST_1:
paper1 = Testpaper('Maths', ['1A', '2C', '3D', '4A', '5A'], '60%')
paper2 = Testpaper('Chemistry', ['1C', '2C', '3D', '4A'], '75%')
paper3 = Testpaper('Computing', ['1D', '2C', '3C', '4B', '5D', '6C', '7A'], '75%')

student1 = Student()
student2 = Student()

student1.take_test(paper1, ['1A', '2D', '3D', '4A', '5A'])
student2.take_test(paper2, ['1C', '2D', '3A', '4C'])
student2.take_test(paper3, ['1A', '2C', '3A', '4C', '5D', '6C', '7B'])

print(student1.tests_taken)
print(student2.tests_taken)

# TEST_2:
paper1 = Testpaper('Maths', ['1A', '2C', '3D', '4A', '5A'], '60%')
paper2 = Testpaper('Chemistry', ['1C', '2C', '3D', '4A'], '75%')
paper3 = Testpaper('Computing', ['1D', '2C', '3C', '4B', '5D', '6C', '7A'], '75%')

student = Student()

print(student.tests_taken)
