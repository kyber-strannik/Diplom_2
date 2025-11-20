import allure
import data
import requests
from urls import UserUrls 
from urls import OrderUrls 


@allure.feature("Получение заказов конкретного пользователя")
class TestUserOrders:
    @allure.title("Получение заказов конкретного пользователя, авторизованный пользователь")
    def test_get_order_auth_user(self, new_user):
        user = requests.post(url=UserUrls.CREATE_USER,json=new_user) 
        headers = {"Authorization": user.json()["accessToken"]}
        ingredients = data.INGREDIENTS
        order = requests.post(url=OrderUrls.CREATE_ORDER, json=ingredients, headers=headers)
        order_number = order.json()["order"]["number"]
        response = requests.get(url=OrderUrls.USER_ORDERS, headers=headers)
        assert response.status_code == 200 and response.json()["orders"][0]["number"] == order_number

    @allure.title("Получение заказов конкретного пользователя, неавторизованный пользователь")
    def test_get_order_unauth_user(self, new_user):
        response = requests.get(url=OrderUrls.USER_ORDERS, headers=new_user)
        assert response.status_code == 401 and "You should be authorised" in response.json()["message"]