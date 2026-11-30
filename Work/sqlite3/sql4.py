import sqlite3
with sqlite3.connect('shop.db') as db:
    con = db.cursor()
    con.execute("DROP TABLE IF EXISTS last_one")
    con.execute("""CREATE TABLE last_one AS
        SELECT products.name, products.price, categories.title 
        FROM products 
        INNER JOIN categories ON products.category_id = categories.id
        """)
