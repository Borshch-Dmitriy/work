class ReadableTextFile:
    def __init__(self, filename):
        self.filename = filename
        self.res = None
    def __enter__(self):
        self.res = open(self.filename, 'r', encoding='utf-8', newline='\n')
        return self.res

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.res is not None:
            self.res.close()
        return False



with open('glados_quotes.txt', 'w', encoding='utf-8') as file:
    print('Только посмотрите!', file=file)
    print('Как величаво она парит в воздухе', file=file)
    print('Как орел', file=file)
    print('На воздушном шаре', file=file)

with ReadableTextFile('glados_quotes.txt') as file:
    for line in file:
        print(line)
