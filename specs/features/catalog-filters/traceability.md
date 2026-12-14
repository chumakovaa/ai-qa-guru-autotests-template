# Трассировка: фильтры и пагинация каталога

Требование -> кейс -> автотест. Автотесты - в `tests/api/test_catalog.py`. Общая картина покрытия по всем BS: `make trace`.

| BS | Кейс | Автотест |
|---|---|---|
| BS-8 | TD-CAT-01 | нет автотеста |
| BS-8 | TD-CAT-02 | test_limit_outside_range_rejected |
| BS-8 | TD-CAT-03 | нет автотеста |
| BS-8 | TD-CAT-04 | нет автотеста |
| BS-9 | TD-CAT-05 | test_price_filter_bounds_inclusive |
| BS-9, BS-10 | TD-CAT-06 | нет автотеста |
| BS-10 | TD-CAT-07 | нет автотеста |
| BS-11 | TD-CAT-08 | нет автотеста |
| BS-11 | TD-CAT-09 | нет автотеста |
| BS-11 | TD-CAT-10 | нет автотеста |
| BS-9 | TD-CAT-11 | test_price_filter_min_above_max_returns_empty |
| BS-9 | TD-CAT-12 | test_price_filter_negative_min_price_rejected |
