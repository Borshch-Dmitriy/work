class CounterSettings:
    def __init__(self, allow_float=False, allow_int=False, step=1):
        self.allow_float = allow_float
        self.allow_int = allow_int
        self.step = step


class Counter:
    def __init__(self, start=0, settings=None):
        self.value = start
        self.settings = settings if settings is not None else CounterSettings()

    def inc(self, num=None):
        delta = self.settings.step if num is None else num
        self.value += delta


shared_cfg = CounterSettings(step=5)

c1 = Counter(start=0, settings=shared_cfg)  # передали свой объект настроек
c2 = Counter(start=0)                       # settings=None -> создастся свой CounterSettings()
c3 = Counter(start=0)                       # settings=None -> создастся ещё один CounterSettings()

c1.inc()
c2.inc()
c3.inc()

print("После первого inc:")
print("c1:", c1.value, "c2:", c2.value, "c3:", c3.value)  # 5, 1, 1

# Меняем шаг у c2 — на c1 и c3 это не влияет
c2.settings.step = 10

c1.inc()
c2.inc()
c3.inc()

print("После смены шага у c2 и второго inc:")
print("c1:", c1.value, "c2:", c2.value, "c3:", c3.value)  # 10, 11, 2
