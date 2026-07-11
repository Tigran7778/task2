from .base_page import BasePage
from playwright.sync_api import Page, expect
from enum import StrEnum
from decimal import Decimal


class FilterType(StrEnum):
    PRICE_LOW_TO_HIGH = "Price: low to high"
    PRICE_HIGH_TO_LOW = "Price: high to low"


class SearchResultsPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        # Локаторы в init
        self.price_locator = self.page.locator('//div[contains(@data-testid, "search-result-price-")]')
        self.filter_select_locator = self.page.get_by_test_id('filter-sort')
        self.price_selector = self.page.locator('[data-price]')
        self.loader = self.page.get_by_test_id('results-loader-svg')

    def get_prices(self, n):
        return [
            Decimal(p.get_attribute('data-price')) / Decimal('100')
            for p in self.price_selector.all()[:n]
        ]

    def wait_for_open(self):
        self.loader.wait_for(state='hidden')

    def apply_filter(self, filter_type):
        self.filter_select_locator.select_option(label=filter_type.value)
