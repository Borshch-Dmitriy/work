from datetime import date
class USADate:
    def __init__(self, year, month, day):
        self.date = date(year, month, day)

    def format(self):
        return f"{self.date.strftime('%m-%d-%Y')}"
    def iso_format(self):
        return f"{self.date.strftime('%Y-%m-%d')}"

class ItalianDate(USADate):

    def format(self):
        return f"{self.date.strftime('%d/%m/%Y')}"

usadate = USADate(2023, 4, 6)

print(usadate.format())
print(usadate.iso_format())
italiandate = ItalianDate(2023, 4, 6)

print(italiandate.format())
print(italiandate.iso_format())
