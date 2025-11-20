import pytest
import requests
import allure
from urls import UserUrls


@allure.feature("Создание пользователя")
class TestCreateUser:
    @allure.title("создать уникального пользователя")
    def test_create_user(self, new_user):
        payload = new_user
        response = requests.post(url=UserUrls.CREATE_USER, json=payload)
        assert response.status_code == 200 and "accessToken" in response.json()

    @allure.title("создать пользователя, который уже зарегистрирован")
    def test_create_registered_user(self, new_user):
        payload = new_user
        requests.post(url=UserUrls.CREATE_USER, json=payload)
        response = requests.post(url=UserUrls.CREATE_USER, json=payload) 
        assert response.status_code == 403 and response.json()["success"] is False

    @allure.title("создать пользователя и не заполнить одно из обязательных полей")
    @pytest.mark.parametrize("test_field", ["email", "password", "name"])
    def test_user_incorrect_field(self, new_user, test_field):
        payload = new_user.copy()
        payload.pop(test_field)
        response = requests.post(url=UserUrls.CREATE_USER, json=payload)
        assert response.status_code == 403 and "Email, password and name are required fields" in response.json()["message"]