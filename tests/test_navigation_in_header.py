import allure
from pages.header_components import HeaderComponents


@allure.sub_suite ('class TestButtonNavigationInHeader: Проверки навигации кнопок в шапке страницы')
class TestButtonNavigationInHeader:

    @allure.title ('Переход по клику на кнопку "Конструктор" на главную страницу с разделом "Конструктор"')
    def test_click_constructor_button_navigates_to_main_page(self, go_to_order_feed_page):
        header = HeaderComponents(go_to_order_feed_page)
        header.click_construction_button()
        assert header.check_expected_url_is_main_page()

    @allure.title ('Переход по клику на кнопку "Лента заказов" в раздел "Лента заказов"')
    def test_click_order_feed_button_navigates_to_order_feed_page(self, driver):
        header = HeaderComponents(driver)
        header.click_order_feed_button()
        assert header.check_expected_url_is_order_feed_page()