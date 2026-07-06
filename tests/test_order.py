import pytest

import allure

from data.data import ORDER_DATA

from pages.main_page import MainPage
from pages.order_page import OrderPage


@allure.suite("Оформление заказа")
class TestOrder:

    @pytest.mark.parametrize("name,surname,address,phone,date,comment",ORDER_DATA)
    @pytest.mark.parametrize("button",["top","bottom"])
    
    def test_create_order(
            self,
            driver,
            button,
            name,
            surname,
            address,
            phone,
            date,
            comment
    ):

        page = MainPage(driver)
        page.open()
        if button == "top":
            page.click_top_order_button()
        else:
            page.click_bottom_order_button()

        order = OrderPage(driver)

        order.fill_first_page(
            name,
            surname,
            address,
            phone
        )

        order.fill_second_page(
            date,
            comment
        )

        assert "Заказ оформлен" in order.is_order_created()