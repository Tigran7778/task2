import pytest
from playwright.sync_api import sync_playwright
from pages.search_results_page import SearchResultsPage, FilterType
from pages.main_page import MainPage
from configs.config_reader import ConfigReader


@pytest.mark.parametrize("name", ["city", "habits"])
@pytest.mark.parametrize("n, filter_type", [
    (10, FilterType.PRICE_LOW_TO_HIGH),
    (15, FilterType.PRICE_HIGH_TO_LOW)
])
def test_article_search(browser, name, n, filter_type):
    config = ConfigReader()
    url = config.get_url()

    page = browser.new_page()

    page.goto(url)

    main_page = MainPage(page)
    results_page = SearchResultsPage(page)

    main_page.search_article(name)

    results_page.apply_filter(filter_type)
    results_page.wait_for_open()

    prices = results_page.get_prices(n)
    print(f"Цены: {prices}")

    if filter_type == FilterType.PRICE_LOW_TO_HIGH:
        expected_prices = sorted(prices)
    elif filter_type == FilterType.PRICE_HIGH_TO_LOW:
        expected_prices = sorted(prices, reverse=True)

    assert prices == expected_prices, (
        f"Prices are not sorted correctly for filter - {filter_type}. "
        f"Actual: {prices}, Expected: {expected_prices}"
    )
