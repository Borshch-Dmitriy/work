import sqlite3
with sqlite3.connect("test1.db") as db:
    con = db.cursor()
    con.execute('''CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT NOT NULL,
        age INTEGER NOT NULL
        )''')
    con.execute("""CREATE TABLE IF NOT EXISTS orders (
        id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
        price INTEGER NOT NULL,
        item TEXT NOT NULL
        )""")
    #con.executemany("INSERT INTO users (name,email,age) VALUES (?,?,?)",
        #[("Dima", "dima@ya.ru", 25),
        #("Oksana", "oksana@ya.ru", 25),
        #])
    #con.execute("INSERT INTO orders (price,item) VALUES (?,?)", (100,'mouse'))
    #con.execute("""DELETE FROM users WHERE id > 2""")
    #con.execute("""DELETE FROM orders WHERE id > 1""")
    #con.execute("""UPDATE users SET age = age + 1 """)
    #con.execute("""UPDATE users SET name = 'Dimas' WHERE name = 'Dima'""")
    #for item in con.execute("""SELECT email,name FROM users ORDER BY id DESC LIMIT 2;"""):
        #print(item)
