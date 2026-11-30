import sqlite3
with sqlite3.connect('shop.db') as db:
    con = db.cursor()
    con.execute("DROP TABLE IF EXISTS categories")
    con.execute("DROP TABLE IF EXISTS products")
    con.execute("""CREATE TABLE IF NOT EXISTS categories (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT
        )""")
    con.execute("""CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        price INTEGER,
        category_id INTEGER
        )""")
    cat = [
        ('pc',),
        ('notebook',),
        ('keyboards',),
        ('mouse',),
        ('monitor',),
    ]
    con.executemany(
        "INSERT INTO categories (title) VALUES (?)", cat)
    first1 = [('lenovo',500,2),('asus',600,2),('gigabity',100,1),('makentosh',1500,1)]

    con.executemany("INSERT INTO products (name, price, category_id) VALUES (?,?,?)", first1)
    con.execute("INSERT INTO products (name, price, category_id) VALUES ('aser', 400,2)")
    con.execute("DELETE FROM products WHERE name = 'lenovo'")
    con.execute("UPDATE products SET price = ? WHERE name = 'asus'", (900,))
    con.execute("UPDATE products SET price = ? WHERE name = 'gigabity'",(700,))
    con.execute("ALTER TABLE products ADD COLUMN discount INTEGER")
    con.execute("UPDATE products SET discount = 5 WHERE category_id = '1'")
    con.execute("UPDATE products SET discount = 10 WHERE category_id = '2'")
    result = con.execute("""SELECT products.name, products.price, categories.title 
        FROM products 
        INNER JOIN categories ON products.category_id = categories.id """)
    for row in result:
        print(row)
    pr_sum = con.execute("SELECT products.category_id,SUM(price),products.discount FROM products GROUP BY products.category_id").fetchall()
    for row in pr_sum:
        print(f'В категории номер: {row[0]} общая цена с учетом скидки = {row[1]-(row[1]//100*row[2])}')
    query = con.execute("""SELECT products.name, products.price FROM products WHERE price > (SELECT AVG(price) FROM products) ORDER BY price DESC""")
    for row in query:
        print(f"Название: {row[0]} цена: {row[1]}")
    query_final = con.execute("""SELECT categories.title, COUNT(*)
        FROM categories
        INNER JOIN products ON categories.id = products.category_id WHERE products.price > 500
        GROUP BY products.category_id
        """)
    for row in query_final:
        print(f'В категории: {row[0]} подходит {row[1]} товаров')
