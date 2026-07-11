from playwright.sync_api import Page
from .base_page import BasePage


class MainPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        # Локаторы находящиеся на главной странице
        self.search_input = self.page.get_by_test_id('search-input')
        self.search_button = self.page.get_by_test_id('search-button')

    def search_article(self, name):
        self.search_input.fill(name)
        self.search_button.click()
