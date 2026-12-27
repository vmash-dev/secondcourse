from homework_3_utils import ShoppingCart


class TestShoppingCart:
    def test_add_item_new(self, default_item: dict):
        cart = ShoppingCart()
        cart.add_item(
            default_item["name"],
            default_item["price"],
            default_item["quantity"],
        )
        assert cart.items == [default_item]

    def test_add_item_existing(
            self, cart_with_default_item: ShoppingCart, default_item: dict
    ):
        cart_with_default_item.add_item(default_item["name"], 22, 4)
        assert cart_with_default_item.items == [
            {
                "name": default_item["name"],
                "price": 22,
                "quantity": default_item["quantity"] + 4,
            }
        ]

    def test_add_item_multiple_different(
            self, cart_with_default_item: ShoppingCart, default_item: dict
    ):
        cart_with_default_item.add_item("Apelsini", 22, 4)
        assert cart_with_default_item.items == [
            default_item,
            {"name": "Apelsini", "price": 22, "quantity": 4},
        ]

    def test_remove_item_existing(
            self, cart_with_default_item: ShoppingCart, default_item: dict
    ):
        cart_with_default_item.remove_item(default_item["name"])
        assert cart_with_default_item.items == []

    def test_remove_item_not_existing(
            self, cart_with_default_item: ShoppingCart, default_item: dict
    ):
        cart_with_default_item.remove_item("Apelsini")
        assert cart_with_default_item.items == [default_item]

    def test_get_total_empty_cart(self):
        cart = ShoppingCart()
        assert cart.get_total() == 0

    def test_get_total_single_item(
            self, cart_with_default_item: ShoppingCart, default_item: dict
    ):
        assert (
                cart_with_default_item.get_total()
                == default_item["price"] * default_item["quantity"]
        )

    def test_get_total_multiple_items(
            self, cart_with_default_item: ShoppingCart, default_item: dict
    ):
        cart_with_default_item.add_item("Apelsini", 22, 4)
        expected_total = default_item["price"] * default_item["quantity"] + 22 * 4
        assert cart_with_default_item.get_total() == expected_total
