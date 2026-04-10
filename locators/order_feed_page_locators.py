from selenium.webdriver.common.by import By

# Элементы на экране списка заказов
class OrderFeedPageLocators:

    WORK_AREA = (By.CLASS_NAME, "OrderFeed_orderFeed__2RO_j")  # Основная область страницы с заказами
    TOTAL_ORDERS_COUNTER = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p[contains(@class, 'OrderFeed_number')]")  # Общее количество выполненных заказов за всё время
    TODAY_ORDERS_COUNTER = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p[contains(@class, 'OrderFeed_number')]")  # Количество заказов, оформленных за текущие сутки

    # Идентификатор заказа в общем списке
    @staticmethod
    def order_number_in_order_history(order_number):
        return (By.XPATH, f"//div[contains(@class, 'OrderHistory_textBox__3lgbs')]/p[contains(text(), '{order_number}')]")