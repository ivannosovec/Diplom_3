import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from pages.header_components import HeaderComponents
from curl import *

# Запуск браузеров Chrome и Firefox для тестирования
@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    if request.param == "chrome":
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service)
        driver.maximize_window()
        driver.get(Urls.MAIN_PAGE)
    elif request.param == "firefox":
        service = FirefoxService(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service)
        driver.maximize_window()
        driver.get(Urls.MAIN_PAGE)
    yield driver
    driver.quit()

# Открытие страницы с историей выполненных заказов
@pytest.fixture
def go_to_order_feed_page(driver):
    header = HeaderComponents(driver)
    header.click_order_feed_button()
    header.wait_open_order_feed_page()
    return driver