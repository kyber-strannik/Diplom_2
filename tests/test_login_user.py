import pytest
import allure
import requests
from urls import UserUrls


@allure.feature("Логин пользователя")
class TestLoginUser:
    @allure.title("логин под существующим пользователем")
    def test_login_user(self, new_user):
        payload = new_user
        requests.post(url=UserUrls.CREATE_USER, json=payload)
        response = requests.post(url=UserUrls.LOGIN_USER, json = payload)
        assert response.status_code == 200 and response.json()["success"] == True

    @allure.title("логин с неверным логином и паролем")
    @pytest.mark.parametrize("test_field", ["email", "password"])
    def test_login_incorrect_user(self, new_user,test_field):
        payload = new_user
        requests.post(url=UserUrls.CREATE_USER, json=payload)
        payload.popitem()
        payload[test_field] = "test_field"
        response = requests.post(url=UserUrls.LOGIN_USER, json=payload)
        assert response.status_code == 401 and response.json()["message"] in "email or password are incorrect"
