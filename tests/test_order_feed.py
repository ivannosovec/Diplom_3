import pytest
import allure
from pages.order_feed_page import OrderFeedPage
from pages.header_components import HeaderComponents
from pages.main_page import Constructor
from data import *


@allure.sub_suite ('class TestOrderFeedCreate: Проверки изменений в разделе "Лента заказов" после созданиия нового заказа')
class TestOrderFeedCreate:


    @allure.title ('При создании нового заказа счётчики "Выполнено за всё время" и "Выполнено за сегодня" увеличиваются')
    @pytest.mark.parametrize("order_counter_method", [OrderFeedPage.number_total_orders, OrderFeedPage.number_today_orders])
    def test_orders_counter_increases(self, go_to_order_feed_page, driver, order_counter_method):
        header = HeaderComponents(go_to_order_feed_page)
        order_feed = OrderFeedPage(driver)
        count_before = order_counter_method(order_feed)
        header.click_construction_button()
        constructor = Constructor(driver)
        ingredient_ids = [buns[0]["id"]]
        constructor.create_order(ingredient_ids, user_data["email"], user_data["password"])
        header.click_order_feed_button()
        count_after = order_counter_method(order_feed)
        assert order_feed.check_number_of_orders_more(count_after, count_before)

    @allure.title('После оформления заказа его номер появляется в разделе "В работе"')
    def test_order_number_in_work(self, driver):
        constructor = Constructor(driver)
        ingredient_ids = [buns[0]["id"]]
        order_number = constructor.create_order(ingredient_ids, user_data["email"], user_data["password"])
        header = HeaderComponents(driver)
        header.click_order_feed_button()
        order_feed = OrderFeedPage(driver)        
        assert order_feed.check_order_number_in_work_section(order_number)