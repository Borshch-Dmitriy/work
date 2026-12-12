class TempAttr:
    def __init__(self, obj, name, value):
        self.obj = obj
        self.name = name
        self.value = value
        self._old_value = None

    def __enter__(self):
        self._old_value = getattr(self.obj, self.name)
        setattr(self.obj, self.name, self.value)
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        setattr(self.obj, self.name, self._old_value)
        return False


class Config:
    debug = False
    retries = 3

cfg = Config()
try:
    with TempAttr(cfg, "debug", True):
        assert cfg.debug is True
        raise RuntimeError("сбой внутри блока")
except RuntimeError:
    pass

assert cfg.debug is False


