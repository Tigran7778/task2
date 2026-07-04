from playwright.sync_api import Page
from configs.config_reader import ConfigReader


class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.config = ConfigReader()

    def wait_for_open(self):
        self.loader.wait_for(state='hidden')
        self.table.wait_for(state='visible')
