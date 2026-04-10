import requests
from curl import Urls  

def load_ingredients_from_api():
    url = f"{Urls.BASE_PAGE}/api/ingredients"  # Эндпоинт для получения списка продуктов
    response = requests.get(url)
    response.raise_for_status()  # Генерируем исключение при ошибке HTTP
    data = response.json().get("data", [])  # Извлекаем массив ингредиентов из ответа

    buns, sauces, filling = [], [], []  # Контейнеры для разных категорий

    for item in data:
        ingredient = {"id": item["_id"], "name": item["name"], "type": item["type"]}
        if item["type"] == "bun":  # Категория «Булочные изделия»
            buns.append(ingredient)
        elif item["type"] == "sauce":  # Категория «Соусы»
            sauces.append(ingredient)
        else:  # Категория «Наполнители»
            filling.append(ingredient)

    all_ingredients = buns + sauces + filling  # Объединённый список всех продуктов
    return buns, sauces, filling, all_ingredients