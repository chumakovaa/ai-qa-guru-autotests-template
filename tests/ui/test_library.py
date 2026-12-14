import allure
import pytest
from core.conditions import have

pytestmark = [allure.epic("Витрина /library"), allure.feature("Каталог")]


@allure.title(
    "Витрина: поиск по названию книги, созданной через API - найдена только она"
)
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.req("BS-1", "BS-4")
def test_search_finds_book_created_via_api(app, books):
    book = books.create()
    app.library_page.open()

    app.library_page.search(book["title"])

    app.library_page.book_cards.should(have.size(1))
    app.library_page.book_card_by(book["title"]).should(have.partial_text(book["isbn"]))


@allure.title("Витрина: книга с остатком 0 - нет в наличии, купить нельзя")
@pytest.mark.req("BS-5")
def test_out_of_stock_book_cannot_be_bought(app, books):
    book = books.create(stock=0)
    app.library_page.open()

    app.library_page.search(book["title"])

    app.library_page.card_should_be_out_of_stock(book["title"])


@allure.title("Витрина: поиск - в журнале запросов виден GET /books с текстом поиска")
@pytest.mark.req("BS-6")
def test_search_request_is_logged(app, books):
    book = books.create()
    app.library_page.open()

    app.library_page.search(book["title"])

    logs = app.library_page.log_rows_by_method_and_url_part("GET", "search=")
    logs.should(have.no.size(0))
