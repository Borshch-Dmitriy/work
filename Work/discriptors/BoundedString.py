class BoundedString:
    def __init__(self, min_len = 1, max_len = None):
        if max_len is not None and max_len < min_len:
            raise ValueError('max_limit must be greater than min_limit')
        self.min_len = min_len
        self.max_len = max_len

    def __set_name__(self, owner, name):
        self.private_name = f'_{name}'
        self.public_name = name

    def __get__(self, instance, owner):
        if instance is None:
            return self
        try:
            return instance.__dict__[self.private_name]
        except KeyError:
            return None

    def __set__(self, instance, value):
        if not isinstance(value, str):
            raise TypeError(f'{self.public_name} value must be str')
        if len(value) < self.min_len:
            raise ValueError(f'min_len must be greater than {self.min_len}')
        if self.max_len is not None and len(value) > self.max_len:
            raise ValueError(f'value must be less than {self.max_len}')

        setattr(instance, self.private_name, value)

    def __delete__(self, instance):
        if self.private_name in instance.__dict__:
            del instance.__dict__[self.private_name]

class User:
    username = BoundedString(min_len=3, max_len=15)
    bio = BoundedString(max_len=160)


u = User()
u.username = "alex_dev"
print(u.username)  # "alex_dev"
print(User.username)  # <__main__.BoundedString object at ...>

u.username = "abkiki"  # должно поднять ValueError
print(u.username)
del u.username
print(u.username)



