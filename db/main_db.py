import sqlite3

connect = sqlite3.connect(
    'shopping.db',
    check_same_thread=False
)

cursor = connect.cursor()


def init_db():

    cursor.execute(
        '''
        CREATE TABLE IF NOT EXISTS products(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            quantity INTEGER,
            done INTEGER DEFAULT 0
        )
        '''
    )

    connect.commit()


def add_product(name, quantity):

    cursor.execute(
        '''
        INSERT INTO products(
            name,
            quantity
        )
        VALUES(?,?)
        ''',
        (
            name,
            quantity
        )
    )

    connect.commit()


def get_products():

    cursor.execute(
        'SELECT * FROM products'
    )

    return cursor.fetchall()


def update_product_status(product_id, done_status):

    cursor.execute(
        '''
        UPDATE products
        SET done = ?
        WHERE id = ?
        ''',
        (
            done_status,
            product_id
        )
    )

    connect.commit()


def delete_product(product_id):

    cursor.execute(
        '''
        DELETE FROM products
        WHERE id=?
        ''',
        (
            product_id,
        )
    )

    connect.commit()