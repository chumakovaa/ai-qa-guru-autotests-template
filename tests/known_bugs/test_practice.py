"""Тесты на учебные баги тренажера. Красные, пока баг не исправлен: это найденный баг.

В обычный прогон не входят (маркер known_bug), запуск - make test-bugs.
"""

import allure
import pytest

from bookstore.asserts import assert_status, assert_validation_error

pytestmark = [allure.epic("BookShelf API"), allure.feature("Учебные баги")]


@allure.title("Скидка: цена 1000 и скидка 20% - итог 800")
@allure.issue("https://qahacking.up.railway.app/docs#/", "Учебный баг #1")
@pytest.mark.known_bug
@pytest.mark.req("BS-7")
def test_discount_subtracts_percent(api):
    response = api.discount(price=1000, percent=20)

    assert_status(response, 200)
    assert response.json()["final_price"] == 800


@allure.title("Вход: пароль короче 8 символов - ошибка 422 по полю password")
@allure.issue("https://qahacking.up.railway.app/docs#/", "Учебный баг #3")
@pytest.mark.known_bug
@pytest.mark.req("BS-12")
def test_login_short_password_rejected(api):
    response = api.login(username="autotest_user", password="autotes")

    assert_validation_error(response, "password")
