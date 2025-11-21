from decimal import Decimal

from coffee_server.enums import OrderStatus


class OrderSchema:
    order_id: int
    customer_id: int
    product_id: int
    total_price: Decimal
    status: OrderStatus

