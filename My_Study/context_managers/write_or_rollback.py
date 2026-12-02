import os
from contextlib import contextmanager


@contextmanager
def safe_write(filename):
    data = None
    if os.path.exists(filename):
        with open(filename, 'r', encoding='utf-8') as f:
            data = f.read()

    file = open(filename, mode='w', encoding='utf-8')
    try:
        yield file
    except Exception as e:
        print("Во время записи в файл было возбуждено исключение", type(e).__name__)
        file.close()
        if data is not None:
            with open(filename, mode='w', encoding='utf-8') as f:
                f.write(data)
        else:
            os.remove(filename)
    else:
        file.close()

with safe_write('under_tale.txt') as file:
    file.write('Тень от руин нависает над вами, наполняя вас решительностью\n')

with safe_write('under_tale.txt') as file:
    print('Под весёлый шорох листвы вы наполняетесь решительностью', file=file, flush=True)
    raise ValueError

with open('under_tale.txt') as file:
    print(file.read())
