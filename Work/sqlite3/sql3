import sqlite3

with sqlite3.connect('test1.db') as db:
    sql = db.cursor()
    data = [
        ('Дым', 'dim@ya.ru', 30),
        ('Витя', 'vita@ya.ru', 60),
    ]

    sql.executemany(
        "INSERT INTO users (name, email, age) VALUES (?, ?, ?)",
        data
    )
