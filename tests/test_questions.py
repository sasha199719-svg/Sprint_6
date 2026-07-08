import pytest
import allure

from selenium.webdriver.common.by import By

from pages.main_page import MainPage
from data.data import BASE_URL
from data.data import FAQ_DATA

@allure.title("Проверка отображения ответа на вопрос в разделе FAQ")
@pytest.mark.parametrize("question_id, answer_id, expected_text",FAQ_DATA)
def test_faq(driver, question_id, answer_id, expected_text):

    page = MainPage(driver)
    page.open()

    question = (By.ID, question_id)
    answer = (By.ID, answer_id)

    page.click_question(question)

    assert page.get_answer_text(answer) == expected_text