import uvicorn
from fastapi import FastAPI

from src.coffee_server.config import settings
from src.coffee_server.customers.router import router as customers_router
from src.coffee_server.orders.router import router as orders_router
from src.coffee_server.products.router import router as products_router

app = FastAPI()
app.include_router(customers_router)
app.include_router(orders_router)
app.include_router(products_router)


@app.get("/")
def get_home():
    return {"message": settings.secret}


@app.get("/products")
def get_products():
    return {"products": [
        {
            "id": 1,
            "category": "coffee",
            "name": "cafe latte",
            "isAvailable": True
        }
    ]}


if __name__ == "__main__":
    uvicorn.run("main:app", host=settings.host, reload=True)
