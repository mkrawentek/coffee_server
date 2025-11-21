from logging import getLogger

from coffee_server.enums import OrderStatus

logger = getLogger(__name__)


class InvalidStatusTransition(Exception):
    """Custom Exception"""
    pass


class Order:
    allowed_transitions = {
        OrderStatus.NEW: {OrderStatus.PENDING, OrderStatus.CANCELLED},
        OrderStatus.PENDING: {OrderStatus.IN_DELIVERY, OrderStatus.CANCELLED},
        OrderStatus.IN_DELIVERY: {OrderStatus.DELIVERED},
        OrderStatus.DELIVERED: set(),
        OrderStatus.CANCELLED: set()
    }

    def __init__(self, order_id):
        self.order_id = order_id
        self.status = OrderStatus.NEW

    def update_status(self, new_status: OrderStatus):
        if new_status in self.allowed_transitions[self.status]:
            self.status = new_status
            logger.info(f"The status of your order {self.order_id} has changed to {self.status}.")
        else:
            raise InvalidStatusTransition(f"You cannot change the status from {self.status} to {new_status}.")


    def get_order_status(self):
        return self.status
