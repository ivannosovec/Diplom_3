from selenium.webdriver.common.by import By

# Элементы на странице входа в систему
class LoginPageLocators:

    EMAIL_INPUT = (By.NAME, "name")  # Поле для ввода электронной почты
    PASSWORD_INPUT = (By.NAME, "Пароль")  # Поле для ввода пароля
    LOGIN_SUBMIT_BUTTON = (By.XPATH, "//button[text()='Войти']")  # Кнопка подтверждения входа