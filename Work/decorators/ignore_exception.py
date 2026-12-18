from functools import wraps

class ignore_exception:
    def __init__(self, *types):
        self.types = types

    def __call__(self, func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            try:
                return func(*args, **kwargs)
            except Exception as e:
                if isinstance(e, self.types):
                    print(f"Исключение {type(e).__name__} обработано")
                else:
                    raise
        return wrapper

# INPUT DATA:

# TEST_1:
@ignore_exception(ZeroDivisionError, TypeError, ValueError)
def func(x):
    return 1 / x


func(0)

# TEST_2:
min = ignore_exception(ZeroDivisionError)(min)

try:
    print(min(1, '2', 3, [4, 5]))
except Exception as error:
    print(type(error))


# TEST_3:
@ignore_exception()
def func():
    raise ValueError


try:
    func()
except Exception as error:
    print(type(error))
