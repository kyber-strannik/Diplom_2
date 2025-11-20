import pytest
import requests
import allure
import random
from urls import UserUrls


@allure.feature("Изменение данных пользователя")
class TestChangeUserCred:
    @allure.title("Изменение данных пользователя с авторизацией")
    @pytest.mark.parametrize("cred, data", [("email", f"test{random.randint(10000, 99999)}@mail.ru"),
                                             ("password", "sdfgsdgs1"),
                                             ("name", "DESTROYER666")])
    def test_change_authorized_user_cred(self, new_user, cred, data):        
        requests.post(url=UserUrls.CREATE_USER,json=new_user)  
        json_data = new_user.copy()
        login_response=requests.post(url=UserUrls.LOGIN_USER,json=json_data)
        token = login_response.json()["accessToken"]
        headers = {"Authorization": token}
        json_data[cred]=data
        pach_user = requests.patch(url=UserUrls.DATA_USER, json=json_data, headers=headers) 
        assert pach_user.status_code == 200 and pach_user.json()["success"] == True

    @allure.title("Изменение данных пользователя без авторизации")
    @pytest.mark.parametrize("cred, data", [("email", f"test{random.randint(10000, 99999)}@mail.ru"),
                                             ("password", "sdfgsdgs1"),
                                             ("name", "DESTROYER666")])
    def test_change_not_authorized_user_cred(self, new_user, cred, data):        
        requests.post(url=UserUrls.CREATE_USER,json=new_user)  
        json_data = new_user.copy()
        json_data[cred]=data
        pach_user = requests.patch(url=UserUrls.DATA_USER, json=json_data)
        assert pach_user.status_code == 401 and "You should be authorised" in pach_user.json()["message"]

