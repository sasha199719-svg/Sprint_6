import pytest
import allure

from data.data import BASE_URL
from pages.main_page import MainPage

class TestNavigation:

    @allure.title("Проверка перехода на главную страницу при клике на логотип самоката")
    def test_scooter_logo(self, driver):

        page = MainPage(driver)
        page.open()
        page.click_top_order_button()
        page.click_scooter_logo()

        assert page.get_current_url() == BASE_URL

    @allure.title("Проверка перехода на страницу Дзена при клике на логотип Яндекса")
    def test_yandex_logo(self, driver):

        page = MainPage(driver)
        page.open()
        page.click_yandex_logo()
        page.switch_to_new_window()

        assert "dzen.ru" in page.get_current_url()
        