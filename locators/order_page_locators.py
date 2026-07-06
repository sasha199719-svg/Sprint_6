from selenium.webdriver.common.by import By


class OrderPageLocators:

    NAME = (By.XPATH, "//input[@placeholder='* Имя']")
    SURNAME = (By.XPATH, "//input[@placeholder='* Фамилия']")
    ADDRESS = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
    METRO = (By.CLASS_NAME, "select-search__input")
    METRO_INPUT = (By.CLASS_NAME, "select-search__input")
    PHONE = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")
    NEXT_BUTTON = (By.XPATH,"//button[text()='Далее']")

    DATE = (By.XPATH,"//input[@placeholder='* Когда привезти самокат']")
    RENT = (By.CLASS_NAME,"Dropdown-placeholder")
    RENT_ONE_DAY = (By.XPATH,"//div[text()='сутки']")
    BLACK_COLOR = (By.ID,"black")
    COMMENT = (By.XPATH,"//input[@placeholder='Комментарий для курьера']")
    ORDER_BUTTON = (By.XPATH,"(//button[text()='Заказать'])[2]")
    YES_BUTTON = (By.XPATH,"//button[text()='Да']")

    ORDER_SUCCESS = (By.CLASS_NAME,"Order_ModalHeader__3FDaJ")