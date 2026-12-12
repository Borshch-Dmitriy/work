from time import perf_counter, sleep

class Timer:
    def __init__(self, name):
        self.name = name
        self.res = None

    def __enter__(self):
        self.start = perf_counter()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.res = perf_counter() - self.start
        if exc_type is not None:
            print(f"[{self.name}] Упало за {self.res:.3f}s. Traceback:")

        else:
            print(f"[{self.name}] {self.res:.3f}s")
        return False  # пробрасываем ошибку дальше после вывода traceback


with Timer("обработка данных") as t:
    sleep(0.2)
    raise ValueError("битые данные")
