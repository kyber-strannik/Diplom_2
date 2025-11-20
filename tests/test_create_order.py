import allure
import data
import requests
from urls import UserUrls
from urls import OrderUrls

@allure.feature("Тест создания заказа")
class TestCreateOrder:
    @allure.title("Создание заказа с авторизацией")
    def test_create_order_auth_user(self, new_user):
        user = requests.post(url=UserUrls.CREATE_USER,json=new_user) 
        ingredients = data.INGREDIENTS
        headers = {"Authorization": user.json()["accessToken"]}
        order = requests.post(url=OrderUrls.CREATE_ORDER, json=ingredients, headers=headers)
        assert order.status_code == 200 and order.json()["success"] == True

    allure.title("Создание заказа без авторизации с ингредиентами")
    def test_create_order_unauth_user_and_ingredients(self):        
        ingredients = data.INGREDIENTS        
        order = requests.post(url=OrderUrls.CREATE_ORDER, json=ingredients)
        assert order.status_code == 200 and "number" in  order.json()["order"]

    allure.title("Создание заказа без ингредиентов")
    def test_create_order_no_ingredients(self):
        ingredients = data.NO_INGREDIENTS
        order = requests.post(url=OrderUrls.CREATE_ORDER, json=ingredients)
        assert order.status_code == 400 and "Ingredient ids must be provided" in order.json()["message"]

    allure.title("Создание заказа с неверным хешем ингредиентов")
    def test_create_order_bad_hash(self, new_user):
        user = requests.post(url=UserUrls.CREATE_USER,json=new_user)
        ingredients = data.BAD_HASH_INGREDIENTS
        headers = {"Authorization": user.json()["accessToken"]}
        order = requests.post(url=OrderUrls.CREATE_ORDER, json=ingredients, headers=headers)
        assert order.status_code == 500 