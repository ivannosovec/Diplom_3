import pytest
import allure
from pages.main_page import Constructor
from data import *


@allure.sub_suite ('class TestConstructorSection: Проверки работы Конструктора')
class TestConstructorSection:


    @pytest.mark.parametrize("ingredient", all_ingredients, ids=[ingredient["name"] for ingredient in all_ingredients])
    def test_ingredient_popup_opens(self, driver, ingredient):

        ingredient_id = ingredient["id"]
        ingredient_name = ingredient["name"]
        allure.dynamic.title(f"Клик по карточке ингредиента: {ingredient_name}")
        allure.dynamic.description(f"Если кликнуть на '{ingredient_name}', должно появиться всплывающее окно с его деталями")

        constructor = Constructor(driver)
        constructor.click_ingredient_card(ingredient_id)
        assert constructor.check_ingredient_popup_is_visible(ingredient_id), \
            f"Всплывающее окно для '{ingredient_name}' не появилось"
        

    @allure.title("Всплывающее окно с деталями ингредиента закрывается кликом по крестику")
    @pytest.mark.parametrize("ingredient", all_ingredients, ids=[ingredient["name"] for ingredient in all_ingredients])
    def test_ingredient_popup_closed(self, driver, ingredient):
        ingredient_id = ingredient["id"]
        ingredient_name = ingredient["name"]
        allure.dynamic.description(f"Проверяем, что окно деталей '{ingredient_name}' закрывается кликом по крестику")

        constructor = Constructor(driver)
        constructor.click_ingredient_card(ingredient_id)    
        constructor.click_popup_close_button()
        assert constructor.check_ingredient_popup_is_not_visible(), \
            f"Всплывающее окно '{ingredient_name}' не закрылось после клика по крестику"


    @allure.title("Проверка увеличения счётчика ингредиента при добавлении в корзину")
    @allure.description("Если кладем булку - счетчик увеличивается на 2, если другие ингредиенты - на 1")
    @pytest.mark.parametrize("ingredient, expected_count", [(i, 2) for i in buns] + [(i, 1) for i in sauces + filling])   
    def test_add_ingredient_count_increases(self, driver, ingredient, expected_count):
        constructor = Constructor(driver)
        ingredient_id = ingredient["id"]
        constructor.add_ingredient_to_basket(ingredient_id)
        assert constructor.check_ingredient_counter(ingredient_id, expected_count), \
            (f"Счётчик для ингредиента не соответствует ожидаемому значению {expected_count}")