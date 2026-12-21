from datetime import date, timedelta
from enum import Enum


class Weekday(Enum):
    MONDAY = 0
    TUESDAY = 1
    WEDNESDAY = 2
    THURSDAY = 3
    FRIDAY = 4
    SATURDAY = 5
    SUNDAY = 6


class NextDate:
    def __init__(self, today: date, weekday: Weekday, considering_today: bool = False):
        self.today = today
        self.weekday = weekday
        self.considering_today = considering_today

    def days_until(self) -> int:
        diff = (self.weekday.value - self.today.weekday()) % 7
        if diff == 0 and not self.considering_today:
            return 7
        return diff

    def date(self) -> date:
        return self.today + timedelta(days=self.days_until())

from datetime import date

today = date(2023, 4, 17)                              # понедельник
next_friday = NextDate(today, Weekday.FRIDAY)          # следующая пятница

print(next_friday.date())
print(next_friday.days_until())
