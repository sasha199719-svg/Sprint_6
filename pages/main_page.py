from data.data import BASE_URL
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage
import allure

class MainPage(BasePage):
    
    @allure.step("Открытие главной страницы")
    def open(self):
        super().open(BASE_URL)

    @allure.step("Принятие cookie")
    def accept_cookie(self):
        if self.is_element_present(MainPageLocators.COOKIE_BUTTON):
            self.click(MainPageLocators.COOKIE_BUTTON)

    @allure.step("Клик по верхней кнопке заказа")
    def click_top_order_button(self):
        self.click(MainPageLocators.ORDER_BUTTON_TOP)

    @allure.step("Клик по нижней кнопке заказа")
    def click_bottom_order_button(self):
        self.scroll_to_element(MainPageLocators.ORDER_BUTTON_BOTTOM)
        self.accept_cookie()
        self.click(MainPageLocators.ORDER_BUTTON_BOTTOM)

    @allure.step("Клик по логотипу самоката")
    def click_scooter_logo(self):
        self.click(MainPageLocators.SCOOTER_LOGO)

    @allure.step("Клик по логотипу Яндекса")
    def click_yandex_logo(self):
        self.click(MainPageLocators.YANDEX_LOGO)

    @allure.step("Клик по вопросу")
    def click_question(self, locator):
        self.scroll_to_element(locator)
        self.click(locator)

    @allure.step("Получение текста ответа")
    def get_answer_text(self, locator):
        return self.get_text(locator)