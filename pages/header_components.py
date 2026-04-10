import allure
from pages.base_page import BasePage
from locators.header_components_locators import HeaderComponentsLocators
from locators.order_feed_page_locators import OrderFeedPageLocators
from curl import Urls


class HeaderComponents(BasePage):

    @allure.step('Клик на кнопку "Лента заказов"')
    def click_order_feed_button(self):
        self.click_on_element(HeaderComponentsLocators.ORDER_FEED_BUTTON)

    @allure.step('Проверяем, что текущий URL - страница "Лента заказов"')
    def check_expected_url_is_order_feed_page(self):
        return self.get_current_url() == Urls.ORDER_FEED_PAGE 

    @allure.step('Ждем открытия страницы с лентой заказов')
    def wait_open_order_feed_page(self):
        self.wait_for_element(OrderFeedPageLocators.WORK_AREA)

    @allure.step('Клик на кнопку "Конструктор"')
    def click_construction_button(self):
        self.click_on_element(HeaderComponentsLocators.CONSTRUCTOR_BUTTON)

    @allure.step('Проверяем, что текущий URL - главная страницы')
    def check_expected_url_is_main_page(self):
        return self.get_current_url() == Urls.MAIN_PAGE
    
    @allure.step('Клик на кнопку "Личный кабинет"')
    def click_account_button(self):
        self.click_on_element(HeaderComponentsLocators.ACCOUNT_BUTTON)