from fastapi import FastAPI, HTTPException
from database import get_connection
from pydantic import BaseModel
from services.order_service import create_order, change_order_status
from repositories.product_repository import get_all_products
from repositories.order_repository import get_order_by_id, get_order_items, get_all_orders
from services.product_service import create_product
from decimal import Decimal
app = FastAPI()


@app.get("/orders/{order_id}")
def read_order(order_id: int):
    with get_connection() as conn:
        order = get_order_by_id(conn, order_id)
        items = get_order_items(conn, order_id)

    if order is None:
        raise HTTPException(status_code=404, detail="Order not found")

    return {
        "id": order[0],
        "customer_id": order[1],
        "order_date": order[2],
        "status": order[3],
        "total_price": order[4],
        "items": items,
    }

class OrderItemIn(BaseModel):
    product_id: int
    quantity: int

class OrderIn(BaseModel):
    customer_id: int
    items: list[OrderItemIn]

@app.post("/orders", status_code=201)
def create_new_order(order: OrderIn):
    items = [item.model_dump() for item in order.items]
    try:
        with get_connection() as conn:
            order_id = create_order(conn, order.customer_id, items)
    except (ValueError, TypeError) as error:
        raise HTTPException(status_code=400, detail=str(error))
    return {"order_id": order_id}

@app.get("/products")
def read_products():
    with get_connection() as conn:
        return get_all_products(conn)

class StatusIn(BaseModel):
    status: str

@app.patch("/orders/{order_id}/status")
def update_status(order_id: int, body: StatusIn):
    try:
        with get_connection() as conn:
            change_order_status(conn, order_id, body.status)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))
    except LookupError as error:
        raise HTTPException(status_code=404, detail=str(error))
    return {"order_id": order_id, "status": body.status}

@app.get("/orders")
def read_all_orders():
    with get_connection() as conn:
        return get_all_orders(conn)

class ProductIn(BaseModel):
    name: str
    base_price: Decimal
    description: str = ""
    image_url: str = ""


@app.post("/products", status_code=201)
def create_new_product(product: ProductIn):
    try:
        with get_connection() as conn:
            product_id = create_product(
                conn, product.name, product.base_price,
                product.description, product.image_url,
            )
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))
    return {"product_id": product_id}
