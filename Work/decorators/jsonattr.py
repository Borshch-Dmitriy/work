import json


def jsonattr(filename):
    def decorator(cls):
        with open(filename, mode='r',encoding='utf-8') as f:
            obj = json.load(f)
            for k, v in obj.items():
                setattr(cls,k,v)
        return cls
    return decorator



with open('test.json', 'w') as file:
    file.write('{"x": 1, "y": 2}')

@jsonattr('test.json')
class MyClass:
    pass

print(MyClass.x)
print(MyClass.y)
