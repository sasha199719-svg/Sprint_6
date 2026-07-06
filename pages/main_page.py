from data.data import BASE_URL
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):

    def open(self):
        self.driver.get(BASE_URL)

    def accept_cookie(self):
        if self.is_element_present(MainPageLocators.COOKIE_BUTTON):
            self.click(MainPageLocators.COOKIE_BUTTON)

    def click_top_order_button(self):
        self.click(MainPageLocators.ORDER_BUTTON_TOP)

    def click_bottom_order_button(self):
        self.scroll_to_element(MainPageLocators.ORDER_BUTTON_BOTTOM)
        self.accept_cookie()
        self.click(MainPageLocators.ORDER_BUTTON_BOTTOM)

    def click_scooter_logo(self):
        self.click(MainPageLocators.SCOOTER_LOGO)

    def click_yandex_logo(self):
        self.click(MainPageLocators.YANDEX_LOGO)

    def click_question(self, locator):
        self.scroll_to_element(locator)
        self.click(locator)

    def get_answer_text(self, locator):
        return self.get_text(locator)