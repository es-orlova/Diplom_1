import pytest
from burger import Burger
from ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING
from mocks import MockBun, MockIngredient
from data import INGREDIENTS_TO_ADD

class TestBurger:

    def test_set_buns_sets_bun_correctly(self):
        burger = Burger()
        mock_bun = MockBun("Test Bun", 100)
        burger.set_buns(mock_bun)
        assert burger.bun == mock_bun
        assert burger.bun.get_name() == "Test Bun"

    @pytest.mark.parametrize("ingredient_type, name, price", INGREDIENTS_TO_ADD)
    def test_add_ingredient_adds_to_list(self, ingredient_type, name, price):
        burger = Burger()
        mock_ingredient = MockIngredient(ingredient_type, name, price)
        burger.add_ingredient(mock_ingredient)
        assert len(burger.ingredients) == 1
        assert burger.ingredients[0] == mock_ingredient
        assert burger.ingredients[0].get_price() == price

    def test_remove_ingredient_removes_by_index(self):
        burger = Burger()
        mock_ingredient_1 = MockIngredient(INGREDIENT_TYPE_SAUCE, "Sauce", 50)
        mock_ingredient_2 = MockIngredient(INGREDIENT_TYPE_FILLING, "Meat", 100)
        burger.ingredients = [mock_ingredient_1, mock_ingredient_2]
        burger.remove_ingredient(0)
        assert len(burger.ingredients) == 1
        assert burger.ingredients[0] == mock_ingredient_2

    def test_move_ingredient_changes_order(self):
        burger = Burger()
        mock_ingredient_1 = MockIngredient(INGREDIENT_TYPE_SAUCE, "A", 10)
        mock_ingredient_2 = MockIngredient(INGREDIENT_TYPE_FILLING, "B", 20)
        burger.ingredients = [mock_ingredient_1, mock_ingredient_2]
        burger.move_ingredient(0, 1)
        assert burger.ingredients[0] == mock_ingredient_2
        assert burger.ingredients[1] == mock_ingredient_1

    def test_get_price_calculates_correct_sum(self):
        burger = Burger()
        mock_bun = MockBun("Black Bun", 100)
        burger.set_buns(mock_bun)
        mock_ing_1 = MockIngredient(INGREDIENT_TYPE_SAUCE, "Sauce", 50)
        mock_ing_2 = MockIngredient(INGREDIENT_TYPE_FILLING, "Meat", 200)
        burger.add_ingredient(mock_ing_1)
        burger.add_ingredient(mock_ing_2)
        assert burger.get_price() == 450

    def test_get_receipt_returns_correct_string(self):
        burger = Burger()
        mock_bun = MockBun("Fluorescent Bun", 98)
        mock_ingredient = MockIngredient(INGREDIENT_TYPE_SAUCE, "Space Sauce", 15)
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)
        expected_price = (98 * 2) + 15
        expected_receipt = (
            "(==== Fluorescent Bun ====)\n"
            "= sauce Space Sauce =\n"
            "(==== Fluorescent Bun ====)\n\n"
            f"Price: {expected_price}"
        )
        assert burger.get_receipt() == expected_receipt