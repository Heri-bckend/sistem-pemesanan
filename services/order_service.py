# [SERVICE LAYER]
# [SERVICE] Mengelola proses perhitungan pesanan
from repositories.product_repository import get_product_by_id
from repositories.order_repository import save_order, save_order_item, update_order_status
from decimal import Decimal

# [CALCULATION] Menghitung subtotal pesanan
def calculate_subtotal(price,quantity):
    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0")

    if price <= 0:
        raise ValueError("Price must be greater than 0")

    # [BUSINESS LOGIC] Menghitung harga berdasarkan jumlah
    subtotal = price * quantity
    return subtotal


def validate_items (items):
    if not items:
        raise ValueError ("Order must contain at least one item")

    for item in items:
        # Validasi apakah dictionary atau bukan (type data)
        if not isinstance (item, dict):
            raise TypeError ("Each item must be a dictionary")
        
        # Validasi kelengkapan data (apakah item punya key price and quantity)
        if "price" not in item or "quantity" not in item:
            raise ValueError ("Each item must have price and quantity")

        # Validasi tipe data price
        if isinstance (item ["price"], bool) or not isinstance (item ["price"], (int, float, Decimal)):
            raise ValueError("Price must be a number")

        # Validasi tipe data quantity
        if isinstance (item ["quantity"], bool) or not isinstance (item ["quantity"], int):
            raise ValueError("Quantity must be an integer")

        
       
# [SERVICE LAYER]
# [SERVICE] Mengelola proses perhitungan total pesanan
def calculate_order_total(items):
    validate_items (items)

    total = 0

    for item in items:
        # Menghitung subtotal
        subtotal = calculate_subtotal(
            item["price"],
            item["quantity"]
        )

        # Menambahkan subtotal ke total
        total += subtotal
    return total

def create_order(conn, customer_id, items, status="pending"):
    if not items:
        raise ValueError("Order must contain at least one item")

    priced_items = []
    for item in items:
        if not isinstance(item, dict):
            raise TypeError("Each item must be a dictionary")
        if "product_id" not in item or "quantity" not in item:
            raise ValueError("Each item must have product_id and quantity")

        product = get_product_by_id(conn, item["product_id"])
        if product is None:
            raise ValueError("Product not found")
        if not product[3]:
            raise ValueError("Product is not active")

        priced_items.append({
            "product_id": item["product_id"],
            "price": product [2],
            "quantity": item["quantity"],
        })


    total = calculate_order_total(priced_items)
    order_id = save_order(conn, customer_id, status, total)

    for item in priced_items:
        subtotal = calculate_subtotal(item["price"], item["quantity"])
        save_order_item(
            conn, order_id, item["product_id"],
            item["quantity"], item["price"], subtotal,
        )

    return order_id

ALLOWED_STATUSES = ("pending", "diproses", "selesai", "dibatalkan")


def change_order_status(conn, order_id, status):
    if status not in ALLOWED_STATUSES:
        raise ValueError("Invalid status")

    if update_order_status(conn, order_id, status) is None:
        raise LookupError("Order not found")