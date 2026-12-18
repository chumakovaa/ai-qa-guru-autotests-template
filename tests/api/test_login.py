import allure
import pytest

from bookstore.asserts import assert_status

pytestmark = [allure.epic("BookShelf API"), allure.feature("Вход")]

LOGIN = "autotest_user"


@allure.title("Вход: пароль из 8 символов - ответ 200 и статус ok")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.req("BS-12")
def test_eight_char_password_accepted(api):
    response = api.login(username=LOGIN, password="autotest")

    assert_status(response, 200)
    assert response.json()["status"] == "ok"
