from helpers import load_ingredients_from_api

# Списки ингредиентов: булочки, соусы, начинки и полный перечень (идентификаторы и названия)
buns, sauces, filling, all_ingredients = load_ingredients_from_api() 

# Учётные данные для входа в систему
user_data = {
    "email": 'ivanyandex@test.ru',
    "password": 'Qpromes15'
    }