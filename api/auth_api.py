import allure
import requests

from config import API_URL


class AuthApi:
    def __init__(self, session=None):
        self.session = session or requests.Session()
        self.base_url = API_URL

    @allure.step("Регистрация пользователя")
    def register(self, **kwargs):
        return self.session.post(
            f"{self.base_url}/auth/register",
            json=kwargs,
        )

    @allure.step("Логин пользователя: {email}")
    def login(self, email, password):
        return self.session.post(
            f"{self.base_url}/auth/login",
            json={"email": email, "password": password},
        )

    @allure.step("Удаление пользователя")
    def delete_user(self, access_token):
        return self.session.delete(
            f"{self.base_url}/auth/user",
            headers={"Authorization": access_token},
        )