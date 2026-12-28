def save_customer(conn, name, phone, email):
    with conn.cursor() as cur:
        cur.execute(
            "INSERT INTO customer (name, phone, email) "
            "VALUES (%s, %s, %s) RETURNING id",
            (name, phone, email)
        )
        return cur.fetchone()[0]


def get_all_customers(conn):
    with conn.cursor() as cur:
        cur.execute("SELECT id, name, phone, email FROM customer")

        return cur.fetchall()                                   