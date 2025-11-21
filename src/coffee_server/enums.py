from enum import Enum


class OrderStatus(Enum):
    NEW = "new"
    PENDING = "pending"
    IN_DELIVERY = "in_delivery"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"
