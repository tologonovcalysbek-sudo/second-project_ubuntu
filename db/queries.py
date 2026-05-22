from db.main_db import cursor, connect


def add_product(name, quantity):

    cursor.execute(
        """
        INSERT INTO products
        (name, quantity)
        VALUES (?,?)
        """,
        (name, quantity)
    )

    connect.commit()


def get_products():

    cursor.execute(
        "SELECT * FROM products"
    )

    return cursor.fetchall()


def delete_product(id):

    cursor.execute(
        """
        DELETE FROM products
        WHERE id=?
        """,
        (id,)
    )

    connect.commit()


def update_done(id, done):

    cursor.execute(
        """
        UPDATE products
        SET done=?
        WHERE id=?
        """,
        (done, id)
    )

    connect.commit()