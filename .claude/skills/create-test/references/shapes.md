# Форма тестов

## API

```python
@allure.title("Книга: несуществующий id - ошибка 404")
@pytest.mark.req("BS-2")
def test_unknown_book_returns_404(api):
    response = api.get_book(999_999_999)

    assert_status(response, 404)
```

## UI

```python
@allure.title("Витрина: книга с остатком 0 - нет в наличии, купить нельзя")
@pytest.mark.req("BS-5")
def test_out_of_stock_book_cannot_be_bought(app, books):
    book = books.create(stock=0)
    app.library_page.open()

    app.library_page.search(book["title"])

    app.library_page.card_should_be_out_of_stock(book["title"])
```

## Известный баг сервиса

Тест в `tests/known_bugs/`, маркер `@pytest.mark.known_bug`, ожидание - из требования. В обычный прогон не входит, запуск - `make test-bugs`.

Имя теста - по-английски, `test_<объект>_<условие>_<результат>`.
