import allure
from pages.base_page import BasePage
from locators.order_feed_page_locators import OrderFeedPageLocators
from locators.order_feed_page_locators import OrderFeedPageLocators


class OrderFeedPage(BasePage):

    @allure.step('Количество заказов за всего')
    def number_total_orders(self):
        return self.get_text_element(OrderFeedPageLocators.TOTAL_ORDERS_COUNTER)

    @allure.step('Количество заказов за сегодня')
    def number_today_orders(self):
        return self.get_text_element(OrderFeedPageLocators.TODAY_ORDERS_COUNTER)
    
    @allure.step('Проверяем, что количество заказов увеличилось')
    def check_number_of_orders_more(self, count_after, count_before):
        return int(count_after) > int(count_before)

    @allure.step('Проверяем, что номер заказа появляется в разделе "В работе"')
    def check_order_number_in_work_section(self, order_number):
        return self.scroll_to_element(OrderFeedPageLocators.order_number_in_order_history(order_number))