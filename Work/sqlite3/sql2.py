import sqlite3

with sqlite3.connect("test1.db") as db:
  con = db.cursor()
  con.execute("""DROP TABLE IF EXISTS expensive_orders""")
  con.execute("""CREATE TABLE expensive_orders (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      client_name TEXT,
      item_name TEXT,
      item_price INTEGER
      )""")
  query = """INSERT INTO expensive_orders (client_name, item_name, item_price)
        SELECT users.name,orders.item, orders.price
        FROM users
        INNER JOIN orders ON users.email = orders.user_id WHERE orders.price > 100"""

  con.execute(query)




