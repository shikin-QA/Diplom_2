import pytest
import requests
from faker import Faker

from api.auth_api import AuthApi
from api.order_api import OrderApi

fake = Faker()


@pytest.fixture
def session():
    with requests.Session() as s:
        yield s


@pytest.fixture
def auth_api(session):
    return AuthApi(session)


@pytest.fixture
def order_api(session):
    return OrderApi(session)


@pytest.fixture
def unique_user():
    return {
        "email": fake.email(),
        "password": "password123",
        "name": fake.first_name(),
    }


@pytest.fixture
def registered_user(auth_api, unique_user):
    response = auth_api.register(**unique_user)
    assert response.status_code == 200, f"Не удалось создать пользователя: {response.text}"
    data = response.json()
    yield {
        "user": unique_user,
        "access_token": data["accessToken"],
        "refresh_token": data["refreshToken"],
    }
    auth_api.delete_user(data["accessToken"])


@pytest.fixture
def auth_token(registered_user):
    return registered_user["access_token"]


@pytest.fixture(scope="session")
def ingredient_ids():
    response = requests.get("https://stellarburgers.education-services.ru/api/ingredients")
    assert response.status_code == 200
    return [item["_id"] for item in response.json()["data"]]
