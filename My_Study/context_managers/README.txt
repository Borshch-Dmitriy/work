# ==========================================
# ШПАРГАЛКА ПО КОНТЕКСТНЫМ МЕНЕДЖЕРАМ (WITH / CONTEXTLIB)
# ==========================================

# 1. БАЗОВЫЙ СИНТАКСИС И ПРОТОКОЛ
# with expr as target:          - вход в контекст, результат __enter__ -> target
# __enter__(self)               - выполняется при входе в блок `with` (обычно возвращает self)
# __exit__(self, type, val, tb) - выполняется при выходе из блока (даже при ошибке)
#   return True                 - подавить исключение (код после `with` продолжит работу)
#   return False / None         - пробросить исключение дальше (поведение по умолчанию)

# 2. НЕСКОЛЬКО МЕНЕДЖЕРОВ В ОДНОМ БЛОКЕ (Python 3.10+)
# with (
#     open("in.txt", "r", encoding="utf-8") as src,
#     open("out.txt", "w", encoding="utf-8") as dst,
# ):
#     dst.write(src.read())

# 3. СОЗДАНИЕ ЧЕРЕЗ КЛАСС (ООП-ПОДХОД)
# class Timer:
#     def __init__(self, name="Блок"):
#         self.name = name
#     def __enter__(self):
#         self.start = time.perf_counter()
#         return self
#     def __exit__(self, exc_type, exc_val, exc_tb):
#         print(f"{self.name}: {time.perf_counter() - self.start:.4f}s")
#         return False

# 4. СОЗДАНИЕ ЧЕРЕЗ ГЕНЕРАТОР (@contextmanager)
# from contextlib import contextmanager
# @contextmanager
# def managed_resource():
#     res = acquire()              # аналог __enter__
#     try:
#         yield res                # значение уходит в переменную после `as`
#     finally:
#         release(res)             # аналог __exit__ (гарантированная очистка)

# 5. ПОЛЕЗНЫЕ ИНСТРУМЕНТЫ ИЗ МОДУЛЯ contextlib
# from contextlib import suppress, redirect_stdout, nullcontext, ExitStack
# suppress(Exc1, Exc2)          - тихо подавляет указанные исключения (как try/except: pass)
# redirect_stdout(stream)       - перенаправляет вывод print() в другой поток (например, io.StringIO())
# nullcontext(value=None)       - пустой менеджер-заглушка (удобно для условного выбора ресурса)
# ExitStack()                   - динамическое управление неизвестным числом контекстных менеджеров

# 6. АСИНХРОННЫЕ КОНТЕКСТНЫЕ МЕНЕДЖЕРЫ (async with)
# __aenter__(self)              - асинхронный вход в контекст (await)
# __aexit__(self, type, val, tb)- асинхронный выход из контекста (await)
# @asynccontextmanager          - декоратор для асинхронных генераторов (из contextlib)
# ==========================================
