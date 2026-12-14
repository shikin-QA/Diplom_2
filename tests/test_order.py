import allure


@allure.feature("Заказы")
class TestOrder:

    @allure.title("Создание заказа с авторизацией и ингредиентами")
    def test_create_order_authorized(self, order_api, auth_token, ingredient_ids):
        response = order_api.create_order(ingredient_ids[:2], auth_token)
        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        assert "order" in body
        assert "number" in body["order"]

    @allure.title("Создание заказа без авторизации")
    def test_create_order_unauthorized(self, order_api, ingredient_ids):
        response = order_api.create_order(ingredient_ids[:2])
        assert response.status_code == 200
        assert response.json()["success"] is True

    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_no_ingredients(self, order_api, auth_token):
        response = order_api.create_order([], auth_token)
        assert response.status_code == 400
        assert response.json()["message"] == "Ingredient ids must be provided"

    @allure.title("Создание заказа с неверным хешем ингредиента")
    def test_create_order_invalid_hash(self, order_api, auth_token):
        response = order_api.create_order(["invalid_hash_12345"], auth_token)
        assert response.status_code == 500
