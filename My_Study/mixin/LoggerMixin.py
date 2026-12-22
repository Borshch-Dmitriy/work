from datetime import datetime
class LoggerMixin:
    def log(self,*data):
        print(f'[{datetime.now().strftime('%d.%m.%Y %H:%M:%S')}] - {data[0]} - {type(self).__name__}: {data[1]}')


class Database(LoggerMixin):
    def connect(self):
        self.log('INFO', 'Выполнено подключение к базе данных.')

    def disconnect(self):
        self.log('INFO', 'Подключение к базе данных закрыто.')

db = Database()
db.connect()
db.disconnect()



