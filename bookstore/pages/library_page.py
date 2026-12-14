"""Page Object витрины /library. Локаторы - по id и классам из разметки витрины, без XPath."""

import allure
from core import browser
from core.conditions import have, be
from core.entities.element import Element, Elements


class LibraryPage:
    def __init__(self):
        self.book_cards = browser.all("#grid .book")
        self.log_rows = browser.all("#dock .log-row")

    def open(self) -> "LibraryPage":
        with allure.step("Открыть витрину /library"):
            browser.open("/library")
            browser.element("#btn-ru").click()
            browser.element("#grid").should(have.no.partial_text("Загрузка"))

        return self

    def search(self, text: str) -> "LibraryPage":
        with allure.step(f'Найти по названию "{text}"'):
            browser.element("#f-search").type(text)
            browser.element("#search-btn").click()

        return self

    def card_should_be_out_of_stock(self, title: str):
        card = self.book_card_by(title)

        card.element("[data-testid=book-stock]").should(have.css_class("out"))
        card.element("[data-testid=buy-button]").should(be.disabled)

    def book_card_by(self, title: str) -> Element:
        """Возвращает #grid .book, внутри которого есть .book-title с {title}"""
        return self.book_cards.element_by_its(".book-title", have.exact_text(title))

    def log_rows_by_method_and_url_part(self, method: str, url_part: str) -> Elements:
        """Возвращает #dock .log-row, внутри которых есть {method} и {url_part}"""
        browser.element("#dock").click()

        return self.log_rows.by_their(".m", have.exact_text(method)).by_their(
            ".u", have.partial_text(url_part)
        )
