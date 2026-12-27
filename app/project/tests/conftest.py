import pytest

from homework_3_utils import ShoppingCart


@pytest.fixture
def default_item() -> dict:
    return {"name": "Mandarinchiki", "price": 20, "quantity": 5}


@pytest.fixture
def cart_with_default_item(default_item: dict) -> ShoppingCart:
    cart = ShoppingCart()
    cart.add_item(
        default_item["name"],
        default_item["price"],
        default_item["quantity"],
    )
    return cart
