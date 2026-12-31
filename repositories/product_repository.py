from psycopg.rows import dict_row

def save_product (conn, name, description, base_price, image_url, is_active):
    with conn.cursor() as cur:
        cur.execute(
            "INSERT INTO product (name, description, base_price, image_url, is_active) "
            "VALUES (%s, %s, %s, %s, %s) RETURNING id",
            (name, description, base_price, image_url, is_active),
        )
        return cur.fetchone()[0]


def get_product_by_id (conn, product_id):
    with conn.cursor() as cur:
        cur.execute(
            "SELECT id, name, base_price, is_active FROM product WHERE id = %s",
            (product_id,),
        )
        
        return cur.fetchone()

def get_all_products(conn):
    with conn.cursor(row_factory=dict_row) as cur:
        cur.execute("SELECT id, name, base_price FROM product WHERE is_active = true ORDER BY id")
        return cur.fetchall()