import pytest
from playwright.sync_api import sync_playwright
from pages.search_results_page import SearchResultsPage, FilterType
from pages.main_page import MainPage
from configs.config_reader import ConfigReader


@pytest.fixture
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        yield browser
        browser.close()


@pytest.mark.parametrize("name, n, filter_type", [
    pytest.param("city", 10, "Price: low to high"),
    pytest.param("city", 15, "Price: high to low"),
    pytest.param("habits", 10, "Price: low to high"),
    pytest.param("habits", 15, "Price: high to low"),
])
def test_article_search(browser, name, n, filter_type):
    config = ConfigReader()
    url = config.get_url()

    page = browser.new_page()

    page.goto(url, wait_until="load", timeout=30000)

    main_page = MainPage(page)
    results_page = SearchResultsPage(page)

    main_page.search_article(name)
    main_page.wait_for_open()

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

    page.close()
