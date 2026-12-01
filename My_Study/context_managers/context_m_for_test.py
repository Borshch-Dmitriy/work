from contextlib import contextmanager

@contextmanager
def trace():
    print('Начало выполнения блока with')
    try:
        yield
    except Exception as error:
        print(f'Во время выполнения блока with возникло исключение {error}')
    finally:
        print('Конец выполнения блока with')


with trace():
    print('Python generation!')

print()

with trace():
    print('Python generation!')
    print(1 / 0)
