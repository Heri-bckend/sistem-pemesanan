import psycopg
from repositories.customer_repository import save_customer, get_all_customers
from repositories.order_repository import get_order_by_id
import os
from dotenv import load_dotenv
load_dotenv()

# [IMPORT] Mengimpor fungsi create_customer
from customer.services import create_customer

customer = create_customer(
    "Sari",
    "0000000000",
    "sari@email.com"
)
print(customer.name)
print(customer.phone)
print(customer.email)

# [IMPORT] Mengimpor fungsi calculate_order_total dari order service
from services.order_service import calculate_order_total, create_order

items = [
    {"price": 200000, "quantity": 3},
    {"price": 600000, "quantity": 1},
]

try:
    total = calculate_order_total(items)
    print(f"Total pesanan: Rp{total:,}")

except (ValueError, TypeError) as error:
    print(f"Validation error:{error}")

password = os.getenv("DB_PASSWORD")

with psycopg.connect(
    host = "localhost",
    port = 5432,
    dbname = "highbury",
    user = "postgres",
    password = password,
) as conn:
    #new_id = save_customer (conn, customer.name, customer.phone, customer.email)
    #print(f"Pelanggan tersimpan dengan id {new_id}")
    
    customers = get_all_customers (conn)
    for row in customers:
        print(row)

    try:
        order_id = create_order(conn, 2, [{"product_id": 99, "quantity": 2}])
        print(f"Pesanan tersimpan dengan id {order_id}")

    except (ValueError, TypeError) as error:
        print(f"Pesanan ditolak: {error}")

    print(get_order_by_id(conn, 1))