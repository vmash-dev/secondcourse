from homework_3_utils import ShoppingCart


class TestShoppingCart:
    def test_add_item_new(self):
        cart = ShoppingCart()
        cart.add_item('Mandarinchiki', 20, 5)
        assert cart.items == [{'name': 'Mandarinchiki', 'price': 20, 'quantity': 5}]

    def test_add_item_existing(self):
        cart = ShoppingCart()
        cart.add_item('Mandarinchiki', 20, 5)
        cart.add_item('Mandarinchiki', 22, 4)
        assert cart.items == [{'name': 'Mandarinchiki', 'price': 22, 'quantity': 9}]

    def test_add_item_multiple_different(self):
        cart = ShoppingCart()
        cart.add_item('Mandarinchiki', 20, 5)
        cart.add_item('Apelsini', 22, 4)
        assert cart.items == [
            {'name': 'Mandarinchiki', 'price': 20, 'quantity': 5},
            {'name': 'Apelsini', 'price': 22, 'quantity': 4},
        ]

    def test_remove_item_existing(self):
        cart = ShoppingCart()
        cart.add_item('Mandarinchiki', 20, 5)
        cart.remove_item('Mandarinchiki')
        assert cart.items == []

    def test_remove_item_not_existing(self):
        cart = ShoppingCart()
        cart.add_item('Mandarinchiki', 20, 5)
        cart.remove_item('Apelsini')
        assert cart.items == [{'name': 'Mandarinchiki', 'price': 20, 'quantity': 5}]

    def test_get_total_empty_cart(self):
        cart = ShoppingCart()
        assert cart.get_total() == 0

    def test_get_total_single_item(self):
        cart = ShoppingCart()
        cart.add_item('Mandarinchiki', 20, 5)
        assert cart.get_total() == 100

    def test_get_total_multiple_items(self):
        cart = ShoppingCart()
        cart.add_item('Mandarinchiki', 20, 5)
        cart.add_item('Apelsini', 22, 4)
        assert cart.get_total() == 188
