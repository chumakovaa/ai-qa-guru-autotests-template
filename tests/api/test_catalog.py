from decimal import Decimal

import allure
import pytest

from bookstore.asserts import assert_status, assert_validation_error

pytestmark = [allure.epic("BookShelf API"), allure.feature("Каталог")]


@allure.title("Каталог: limit за границей 1..100 - ошибка 422 по полю limit")
@pytest.mark.req("BS-8")
@pytest.mark.parametrize("limit", [0, 101])
def test_limit_outside_range_rejected(api, limit):
    response = api.list_books(limit=limit)

    assert_validation_error(response, "limit")


@allure.title("Каталог: цена ровно на границах фильтра - книги в выдаче")
@pytest.mark.req("BS-9")
def test_price_filter_bounds_inclusive(api, books):
    token = books.payload()["title"]
    for price in (100, 200, 300):
        books.create(title=f"{token} {price}", price=price)

    response = api.list_books(search=token, min_price=100, max_price=200, limit=100)

    assert_status(response, 200)
    prices = sorted(Decimal(str(item["price"])) for item in response.json()["items"])
    assert prices == [Decimal("100"), Decimal("200")]


@allure.title("Каталог: min_price больше max_price - пустая выдача")
@pytest.mark.req("BS-9")
def test_price_filter_min_above_max_returns_empty(api, books):
    token = books.payload()["title"]
    own_books = [
        books.create(title=f"{token} {price}", price=price) for price in (100, 200, 300)
    ]
    own_ids = [book["id"] for book in own_books]

    response = api.list_books(search=token, min_price=300, max_price=100, limit=100)

    assert_status(response, 200)
    catalog = response.json()
    with allure.step("Проверить, что в выдаче нет ни одной книги"):
        assert catalog["items"] == [], (
            f"BS-9, AC-6: при min_price=300 > max_price=100 ожидали пустой items, "
            f"получили {catalog['items']}; свои книги: {own_ids}"
        )
        assert catalog["total"] == 0, (
            f"BS-9, AC-6: ожидали total=0, получили {catalog['total']}; свои книги: {own_ids}"
        )


@allure.title("Каталог: отрицательная min_price - ошибка 422 по полю min_price")
@pytest.mark.req("BS-9")
def test_price_filter_negative_min_price_rejected(api):
    response = api.list_books(min_price=-1)

    assert_validation_error(response, "min_price")
