from fastapi import FastAPI, HTTPException
from database import get_connection
from repositories.order_repository import get_order_by_id
from pydantic import BaseModel
from services.order_service import create_order
from repositories.product_repository import get_all_products

app = FastAPI()

@app.get("/orders/{order_id}")
def read_order(order_id: int):
    with get_connection() as conn:
        order = get_order_by_id(conn, order_id)

    if order is None:
        raise HTTPException(status_code=404, detail="Order not found")

    return {
        "id": order[0],
        "customer_id": order[1],
        "order_date": order[2],
        "status": order[3],
        "total_price": order[4],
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
        rows = get_all_products(conn)

    products = []
    for row in rows:
        products.append({"id": row[0], "name": row[1], "base_price": row[2]})
    return products