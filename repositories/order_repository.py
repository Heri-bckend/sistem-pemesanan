from psycopg.rows import dict_row

def save_order (conn, customer_id, status, total_price):
    with conn.cursor() as cur:
        cur.execute(
            "INSERT INTO orders (customer_id, order_date, status, total_price) "
            "VALUES (%s, now(), %s, %s)  RETURNING id",
            (customer_id, status, total_price),
        )

        return cur.fetchone()[0]


def save_order_item (conn, order_id, product_id, quantity, unit_price, subtotal):
    with conn.cursor() as cur:
        cur.execute(
            "INSERT INTO order_items (order_id, product_id, quantity, unit_price, subtotal) "
            "VALUES (%s, %s, %s, %s, %s) RETURNING id",
            (order_id, product_id, quantity, unit_price, subtotal),
        )

        return cur.fetchone()[0]

def get_order_by_id (conn, order_id):
    with conn.cursor() as cur:
        cur.execute(
            "SELECT id, customer_id, order_date, status, total_price "
            "FROM orders WHERE id = %s",
            (order_id,),
        )

        return cur.fetchone()

def get_order_items(conn, order_id):
    with conn.cursor(row_factory=dict_row) as cur:
        cur.execute(
            "SELECT product.name, order_items.quantity, order_items.subtotal "
            "FROM order_items "
            "JOIN product ON product.id = order_items.product_id "
            "WHERE order_items.order_id = %s",
            (order_id,),
        )
        return cur.fetchall()


def update_order_status(conn, order_id, status):
    with conn.cursor() as cur:
        cur.execute(
            "UPDATE orders SET status = %s WHERE id = %s RETURNING id",
            (status, order_id),
        )
        return cur.fetchone()


def get_all_orders(conn):
    with conn.cursor(row_factory=dict_row) as cur:
        cur.execute(
            "SELECT id, customer_id, status, total_price FROM orders ORDER BY id"
        )
        return cur.fetchall()