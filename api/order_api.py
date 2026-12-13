import requests

BASE_URL = "https://stellarburgers.education-services.ru"


class OrderApi:
    def __init__(self, session=None):
        self.session = session or requests.Session()
        self.base_url = BASE_URL

    def get_ingredients(self):
        return self.session.get(f"{self.base_url}/api/ingredients")

    def create_order(self, ingredients, access_token=None):
        headers = {}
        if access_token:
            headers["Authorization"] = access_token
        return self.session.post(
            f"{self.base_url}/api/orders",
            json={"ingredients": ingredients},
            headers=headers,
        )
