from fastapi import APIRouter, HTTPException, status

from src.coffee_server.customers.schema import Customer, UpdateCustomer
from src.coffee_server.customers.models import customers
router = APIRouter(prefix="/customer", tags=["customers"])



@router.get("/")
def get_customers():
    return customers


@router.post("/", status_code=status.HTTP_201_CREATED)
def create_customer(customer: Customer):
    customer_id = customer.customer_id
    customers[customer_id] = customer.model_dump(exclude={"customer_id"})
    return {"message": f"Successfully created customer: {customer}"}


@router.get("/{customer_id}")
def get_customer(customer_id: int):
    if customer_id not in customers:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Customer not found")

    return customers[customer_id]


@router.put("/{customer_id}")
def update_customer(customer_id: int, customer: UpdateCustomer):
    if customer_id not in customers:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Customer not found")

    update_data = customer.model_dump(exclude_unset=True)  # model_dump tworzy słownik; exclude_unset stworzy słownik bez parametrów które nie były ustawiane
    customers[customer_id].update(update_data)
    return {"message": "Successfully updated customer"}


@router.delete("/{customer_id}")
def delete_customer(customer_id: int):
    if customer_id not in customers:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Customer not found")

    del customers[customer_id]
    return {"message": "Successfully deleted customer"}



