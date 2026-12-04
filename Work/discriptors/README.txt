# ==========================================
# ШПАРГАЛКА ПО ДЕСКРИПТОРАМ (PYTHON)
# ==========================================

# 1. ЧТО ТАКОЕ ДЕСКРИПТОР И ПРОТОКОЛ ДЕСКРИПТОРОВ
# Дескриптор — класс, реализующий хотя бы один из магических методов протокола:
# __get__(self, instance, owner)       - чтение атрибута (obj.attr или Class.attr)
# __set__(self, instance, value)       - запись атрибута (obj.attr = value)
# __delete__(self, instance)           - удаление атрибута (del obj.attr)
# __set_name__(self, owner, name)      - вызывается при создании класса; передаёт имя атрибута (Python 3.6+)
#
# Параметры __get__:
# - instance : экземпляр класса (или None, если обращение идёт через сам класс: Class.attr)
# - owner    : класс-владелец дескриптора

# 2. ТИПЫ ДЕСКРИПТОРОВ
# Data descriptor (дескриптор данных): определяет __set__ и/или __delete__
#   -> имеет ПРИОРИТЕТ над словарём экземпляра (instance.__dict__) при чтении!
# Non-data descriptor (дескриптор без записи): определяет ТОЛЬКО __get__
#   -> уступает словарю экземпляра (instance.__dict__["x"] перекроет дескриптор для этого объекта)
#
# Порядок поиска атрибута obj.x:
# 1. Data descriptors из type(obj).__mro__
# 2. obj.__dict__["x"]
# 3. Non-data descriptors и обычные атрибуты из type(obj).__mro__

# 3. БАЗОВЫЙ ПРИМЕР (ВАЛИДАЦИЯ + __set_name__)
# class PositiveInt:
#     def __set_name__(self, owner, name):
#         self.private_name = f"_{name}"
#
#     def __get__(self, instance, owner):
#         if instance is None:
#             return self
#         return getattr(instance, self.private_name, None)
#
#     def __set__(self, instance, value):
#         if not isinstance(value, int) or value <= 0:
#             raise ValueError(f"{self.private_name} должен быть положительным целым числом")
#         setattr(instance, self.private_name, value)
#
# class Order:
#     quantity = PositiveInt()  # __set_name__(Order, "quantity") сработает автоматически

# 4. ХРАНЕНИЕ ДАННЫХ БЕЗ УТЕЧЕК ПАМЯТИ (WeakKeyDictionary и __slots__)
# Ошибка: хранить значение в self.value внутри дескриптора -> перезатирается для всех экземпляров!
# Вариант А — WeakKeyDictionary (не мешает сборщику мусора удалять экземпляры):
# from weakref import WeakKeyDictionary
# class WeakAttr:
#     def __init__(self):
#         self.data = WeakKeyDictionary()
#     def __get__(self, instance, owner):
#         if instance is None:
#             return self
#         return self.data.get(instance)
#     def __set__(self, instance, value):
#         self.data[instance] = value
#
# Вариант Б — запись в instance.__dict__ через name из __set_name__ (быстро и без утечек):
# instance.__dict__[self.name] = value

# 5. КАК УСТРОЕНЫ СТАНДАРТНЫЕ МЕХАНИЗМЫ PYTHON НА ДЕСКРИПТОРАХ
# @property          - data descriptor (__get__, __set__, __delete__) для вычисляемых свойств и геттеров/сеттеров
# @classmethod       - non-data descriptor (__get__), привязывающий метод к классу (cls), а не к экземпляру
# @staticmethod      - non-data descriptor (__get__), возвращающий исходную функцию без привязки аргументов
# Обычные функции    - non-data descriptors (__get__), возвращающие bound method при доступе через экземпляр
# @functools.cached_property - non-data descriptor; вычисляет значение 1 раз и кладёт в instance.__dict__

# 6. ПРАКТИЧЕСКИЕ ПАТТЕРНЫ И ЛОВУШКИ
# - Всегда обрабатывайте instance is None в __get__ (иначе Class.attr упадёт с AttributeError)
# - Для «только для чтения» атрибутов реализуйте __set__, выбрасывающий AttributeError("Read-only")
# - Используйте __delete__, если нужно запретить удаление или сбросить кэш/состояние
# - Не кладите большие объекты в словарь дескриптора по ключу instance без WeakKeyDictionary (утечка памяти)
# - Если нужен простой перехват всех атрибутов без отдельного класса на поле — смотрите __getattr__ / __getattribute__
# ==========================================
