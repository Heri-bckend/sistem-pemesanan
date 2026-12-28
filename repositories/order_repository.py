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