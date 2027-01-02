from repositories.product_repository import save_product


def create_product(conn, name, base_price, description="", image_url=""):
    if not name.strip():
        raise ValueError("Name is required")

    if base_price <= 0:
        raise ValueError ("Price must be greater than 0")

    return save_product(conn, name, description, base_price, image_url, True)