import allure
import pytest


@allure.feature("Пользователь")
class TestAuth:

    @allure.title("Создание уникального пользователя")
    def test_register_unique_user(self, auth_api, unique_user):
        response = auth_api.register(**unique_user)
        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        assert "accessToken" in body
        assert "refreshToken" in body
        assert body["user"]["email"] == unique_user["email"]

    @allure.title("Создание пользователя, который уже зарегистрирован")
    def test_register_existing_user(self, auth_api, registered_user):
        user = registered_user["user"]
        response = auth_api.register(**user)
        assert response.status_code == 403
        assert response.json()["message"] == "User already exists"

    @allure.title("Создание пользователя без обязательного поля: {field}")
    @pytest.mark.parametrize("field", ["email", "password", "name"])
    def test_register_missing_field(self, auth_api, unique_user, field):
        user = unique_user.copy()
        del user[field]
        response = auth_api.register(**user)
        assert response.status_code == 403
        assert "required fields" in response.json()["message"]

    @allure.title("Логин под существующим пользователем")
    def test_login_existing_user(self, auth_api, registered_user):
        user = registered_user["user"]
        response = auth_api.login(user["email"], user["password"])
        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        assert "accessToken" in body

    @allure.title("Логин с неверным логином или паролем: {case}")
    @pytest.mark.parametrize("case, email_suffix, password", [
        ("wrong_password", "", "wrong_password"),
        ("wrong_email", "nonexistent_", None),
    ])
    def test_login_wrong_credentials(self, auth_api, registered_user, case, email_suffix, password):
        user = registered_user["user"]
        email = email_suffix + user["email"] if email_suffix else user["email"]
        pwd = password if password else user["password"]
        response = auth_api.login(email, pwd)
        assert response.status_code == 401
        assert response.json()["message"] == "email or password are incorrect"
