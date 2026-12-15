def easy_peasy(number: int) -> int:
    assert type(number) == int, 'Number must be an integer'
    return pow(number,2)


print(easy_peasy(10))
try:
    print(easy_peasy("10"))
except AssertionError as err:
    print(f"Проверка не прошла: {err}")
