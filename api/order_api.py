import allure
import requests
from config import API_URL


class OrderApi:
    def __init__(self, session=None):
        self.session = session or requests.Session()
        self.base_url = API_URL

    @allure.step("Получение списка ингредиентов")
    def get_ingredients(self):
        return self.session.get(f"{self.base_url}/ingredients")

    @allure.step("Создание заказа")
    def create_order(self, ingredients, access_token=None):
        headers = {}
        if access_token:
            headers["Authorization"] = access_token
        return self.session.post(
            f"{self.base_url}/orders",
            json={"ingredients": ingredients},
            headers=headers,
        )