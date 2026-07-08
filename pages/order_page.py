from selenium.webdriver.common.keys import Keys
from locators.order_page_locators import OrderPageLocators
from pages.base_page import BasePage
import allure

class OrderPage(BasePage):

    @allure.step("Заполнение первой страницы заказа")
    def fill_first_page(self, name, surname, address, phone):

        self.send_keys(OrderPageLocators.NAME, name)
        self.send_keys(OrderPageLocators.SURNAME, surname)
        self.send_keys(OrderPageLocators.ADDRESS, address)

        self.click(OrderPageLocators.METRO)
        self.send_keys(OrderPageLocators.METRO_INPUT, "Черкизовская")
        self.find_element(OrderPageLocators.METRO_INPUT).send_keys(Keys.ARROW_DOWN)
        self.find_element(OrderPageLocators.METRO_INPUT).send_keys(Keys.ENTER)

        self.send_keys(OrderPageLocators.PHONE, phone)

        self.click(OrderPageLocators.NEXT_BUTTON)

    @allure.step("Заполнение второй страницы заказа")
    def fill_second_page(self, date, comment):

        self.click(OrderPageLocators.DATE)

        self.send_keys(OrderPageLocators.DATE, date)
        self.find_element(OrderPageLocators.DATE).send_keys(Keys.ENTER)

        self.click(OrderPageLocators.RENT)
        self.click(OrderPageLocators.RENT_ONE_DAY)

        self.click(OrderPageLocators.BLACK_COLOR)

        self.send_keys(OrderPageLocators.COMMENT, comment)

        self.click(OrderPageLocators.ORDER_BUTTON)

        self.confirm_order()

    @allure.step("Подтвердить оформление заказа")
    def confirm_order(self):
        self.click(OrderPageLocators.YES_BUTTON)

    @allure.step("Проверка успешного оформления заказа")
    def is_order_created(self):
        self.wait_visibility(OrderPageLocators.ORDER_SUCCESS)
        return self.get_text(OrderPageLocators.ORDER_SUCCESS)
    