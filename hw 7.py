
import sqlite3

conn = sqlite3.connect('store.db')

cursor = conn.cursor()
cursor.execute('''
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        price REAL,
        quantity INTEGER
    )
''')


conn.commit()


# CREATE
def create_product(name, price, quantity):
    cursor.execute(
        'INSERT INTO products (name, price, quantity) VALUES (?, ?, ?)',
        (name, price, quantity)
    )
    conn.commit()


# READ
def read_products():
    cursor.execute('SELECT * FROM products')
    products = cursor.fetchall()

    for product in products:
        print(product)


# UPDATE
def update_product(id, price):
    cursor.execute(
        'UPDATE products SET price = ? WHERE id = ?',
        (price, id)
    )
    conn.commit()


# DELETE
def delete_product(id):
    cursor.execute(
        'DELETE FROM products WHERE id = ?',
        (id,)
    )
    conn.commit()


# Проверка CRUD
create_product('Laptop', 75000, 5)
read_products()

update_product(1, 80000)
read_products()

delete_product(1)
read_products()

conn.close()
