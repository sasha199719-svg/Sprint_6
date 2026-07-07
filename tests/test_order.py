import pytest
import allure

from data.data import ORDER_DATA
from pages.main_page import MainPage
from pages.order_page import OrderPage

@allure.title("Оформление заказа через верхнюю кнопку")
@pytest.mark.parametrize("name,surname,address,phone,date,comment",ORDER_DATA)

def test_order_top_button(driver,name,surname,address,phone,date,comment):

        main_page = MainPage(driver)
        order_page = OrderPage(driver)

        main_page.open()
        main_page.click_top_order_button()

        order_page.fill_first_page(name,surname,address,phone)
        order_page.fill_second_page(date,comment)
            
        assert "Заказ оформлен" in order_page.is_order_created()

@allure.title("Оформление заказа через нижнюю кнопку")
@pytest.mark.parametrize("name,surname,address,phone,date,comment",ORDER_DATA)
def test_order_bottom_button(driver,name,surname,address,phone,date,comment):

        main_page = MainPage(driver)
        order_page = OrderPage(driver)

        main_page.open()
        main_page.click_bottom_order_button()

        order_page.fill_first_page(name,surname,address,phone)

        order_page.fill_second_page(date,comment)
            
        assert "Заказ оформлен" in order_page.is_order_created()
