import functools

class exception_decorator:
    def __init__(self, func):
        functools.update_wrapper(self, func)
        self.func = func

    def __call__(self, *args, **kwargs):
        try:
            return self.func(*args, **kwargs), None
        except Exception as e:
            return None, type(e)




# TEST_9:
@exception_decorator
def ttest(a, b):
    assert a >= b


print(ttest(1, 1))
print(ttest(1, 2))
print(ttest(1, '1'))


# TEST_10:
@exception_decorator
def div(a, b):
    return a / b


print(div(1, 2))
print(div(1, 4))
print(div(1, 0))
