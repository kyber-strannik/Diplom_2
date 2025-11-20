import random
import pytest


@pytest.fixture()
def new_user():
    email = f"user{random.randint(10000, 99999)}@mail.ru"
    password = f"password{random.randint(100, 999)}"
    name = f"name{random.randint(100, 999)}"
    return {
        "email": email,
        "password": password,
        "name": name
    }
