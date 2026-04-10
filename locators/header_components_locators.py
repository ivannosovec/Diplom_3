from selenium.webdriver.common.by import By

# Элементы управления на главной странице
class HeaderComponentsLocators:

    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']")  # Раздел «Конструктор»
    ORDER_FEED_BUTTON = (By.XPATH, "//p[text()='Лента Заказов']")  # Раздел «История заказов»