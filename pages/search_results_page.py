from .base_page import BasePage
from playwright.sync_api import Page
from enum import StrEnum


class FilterType(StrEnum):
    PRICE_LOW_TO_HIGH = "Price: low to high"
    PRICE_HIGH_TO_LOW = "Price: high to low"


class SearchResultsPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        # Локаторы в init
        self.price_locator = self.page.locator('//div[@data-testid and contains(@data-testid, "search-result-price-")]')
        self.filter_select_locator = self.page.get_by_test_id('filter-sort')

    def get_prices(self, n):
        return [
            float(p.get_attribute('data-price')) / 100
            for p in self.page.locator('[data-price]').all()[:n]
        ]

    def apply_filter(self, filter_type):
        self.filter_select_locator.select_option(label=filter_type)
        self.page.wait_for_load_state('networkidle')

    def wait_for_open(self):
        # Ждём появления результатов
        self.page.wait_for_load_state('load')
