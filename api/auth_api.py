import requests

BASE_URL = "https://stellarburgers.education-services.ru"


class AuthApi:
    def __init__(self, session=None):
        self.session = session or requests.Session()
        self.base_url = BASE_URL

    def register(self, **kwargs):
        return self.session.post(
            f"{self.base_url}/api/auth/register",
            json=kwargs,
        )

    def login(self, email, password):
        return self.session.post(
            f"{self.base_url}/api/auth/login",
            json={"email": email, "password": password},
        )

    def delete_user(self, access_token):
        return self.session.delete(
            f"{self.base_url}/api/auth/user",
            headers={"Authorization": access_token},
        )