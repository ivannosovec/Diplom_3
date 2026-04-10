from selenium.webdriver.common.by import By

# Элементы на основной странице приложения
class MainPageLocators:

    WORK_AREA = (By.CLASS_NAME, "App_componentContainer__2JC2W")  # Основная область интерфейса
    POPUP = (By.CLASS_NAME, "Modal_modal__container__Wo2l_")  # Всплывающее окно с информацией об ингредиенте
    POPUP_CLOSE_BUTTON = (By.XPATH, "//button[contains(@class, 'close')]")  # Кнопка-крестик для закрытия окна с деталями ингредиента
    CONSTRUCTOR_BASKET = (By.XPATH, "//*[starts-with(@class,'BurgerConstructor_basket__29Cd7')]")  # Корзина конструктора бургера
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти в аккаунт']")  # Кнопка для перехода к авторизации
    CREATE_ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")  # Кнопка отправки заказа
    ORDER_NUMBER_IN_MODAL = (By.XPATH, "//h2[contains(@class, 'Modal_modal__title_shadow__3ikwq')]")  # Номер заказа во всплывающем окне
    CLOSE_ORDER_MODAL_BUTTON = (By.CSS_SELECTOR, "button[class*='Modal_modal__close']")  # Кнопка закрытия модального окна с заказом
    MODAL_ORDER_WINDOW = (By.CSS_SELECTOR, "div[class*='Modal_modal_overlay']")  # Всплывающее окно с информацией о заказе
    
    # Разделы с ингредиентами
    BUN_SECTION = (By.XPATH, "//span[text()='Булки']")  # Категория «Булочные изделия»
    SAUCE_SECTION = (By.XPATH, "//span[text()='Соусы']")  # Категория «Заправки и соусы»
    FILLING_SECTION = (By.XPATH, "//span[text()='Начинки']")  # Категория «Наполнители»

    # Карточки продуктов
    @staticmethod
    def locator_ingredient_card_by_id(ingredient_id):
        return (By.XPATH, f'//a[contains(@href, "/ingredient/{ingredient_id}")]')
    
    # Карточки ингредиентов во всплывающих окнах
    @staticmethod
    def locator_ingredient_popup_by_id(ingredient_id):
        return (By.XPATH, f'//a[contains(@href, "/ingredient/{ingredient_id}")]//p[contains(@class, "counter__num")]')
    
    # Счётчик выбранных ингредиентов
    @staticmethod
    def locator_ingredient_counter(ingredient_id):
        return (By.XPATH, f'//a[contains(@href, "/ingredient/{ingredient_id}")]//p[contains(@class, "counter_counter__num__")]')