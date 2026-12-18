def add_attr_to_class(**attr):
    def decorator(cls):
        for name, value in attr.items():
            setattr(cls, name, value)
        return cls
    return decorator



@add_attr_to_class(first_attr=1, second_attr=2)
class MyClass:
    pass

print(MyClass.first_attr)
print(MyClass.second_attr)
