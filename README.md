# Diplom_2 - API-тесты для Stellar Burgers

## Установка и запуск

    pip install -r requirements.txt
    pytest --alluredir=allure-results
    allure serve allure-results

## Покрытие

- Регистрация пользователя (уникальный, дубликат, без обязательного поля)
- Логин (успех, неверные креды)
- Создание заказа (с/без авторизации, с/без ингредиентов, неверный хеш)
