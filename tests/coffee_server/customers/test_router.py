from unittest.mock import patch

from fastapi.testclient import TestClient
from pytest import fixture
from coffee_server.customers.schema import UpdateCustomer
from main import app

client = TestClient(app)


def test_get_customer_not_found():
    response = client.get("/customer/999")
    assert response.status_code == 404


def test_create_customer():
    response = client.post("/customer/", json={"first_name": "Gosia", "last_name": "Nowak"})
    assert response.status_code == 201, "Invalid status code for customer creation"
    response = client.get("/customer/")
    assert response.status_code == 200, "Successfully got customers"
    assert response.json() == {"1": {"first_name": "Gosia", "last_name": "Nowak"}}


@fixture
def created_customer_id() -> str:
    response = client.post("/customer/", json={"first_name": "Gosia", "last_name": "Nowak"})
    assert response.status_code == 201, "Invalid status code for customer creation"
    response = client.get("/customer/")
    customer_id = list(response.json().keys())[0]
    return customer_id

# @patch("src.coffee_server.customers.models.customers", return_value={"1": {"first_name": "Gosia", "last_name": "Nowak"}})
def test_update_customer(mocker):
    # arrange
    mocker.patch("src.coffee_server.customers.models.customers", {"1": {"first_name": "Gosia", "last_name": "Nowak"}})
    from src.coffee_server.customers.models import customers
    created_customer_id = list(customers.keys())[0]
    # for customer_id, customer_data in customers.items():
    customer_update_data = UpdateCustomer(last_name="Krawentek").model_dump()

    # act
    response = client.put(f"/customer/{created_customer_id}/", json=customer_update_data)

    # assert
    assert response.status_code == 200, "Successfully updated customer"
    assert response.json() == {"message": "Successfully updated customer"}

    response = client.get(f"/customer/{created_customer_id}/")
    assert response.status_code == 200
    updated_customer_data = response.json()

    assert updated_customer_data["last_name"] == "Krawentek"


def test_delete_customer(created_customer_id):
    # act
    response = client.delete(f"/customer/{created_customer_id}/")

    # assert
    assert response.status_code == 200, "Successfully deleted customer"
    assert response.json() == {"message": "Successfully deleted customer"}

    response = client.get(f"/customer/{created_customer_id}/")
    assert response.status_code == 404
