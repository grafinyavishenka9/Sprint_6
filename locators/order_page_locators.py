from selenium.webdriver.common.by import By


class OrderPageLocators:
    COOKIE_BUTTON = [By.ID, "rcc-confirm-button"]
    UPPER_ORDER_BUTTON = [By.CLASS_NAME, "Button_Button__ra12g"]
    LOWER_ORDER_BUTTON = [By.XPATH, '//button[text()="Заказать" and @class = "Button_Button__ra12g Button_Middle__1CSJM"]']
    NAME_FIELD = [By.XPATH, '//input[@placeholder="* Имя"]']
    SURNAME_FIELD = [By.XPATH, '//input[@placeholder="* Фамилия"]']
    ADDRESS_FIELD = [By.XPATH, '//input[@placeholder="* Адрес: куда привезти заказ"]']
    METRO_FIELD = [By.XPATH, '//input[@placeholder="* Станция метро"]']
    PHONE_FIELD = [By.XPATH, '//input[@placeholder="* Телефон: на него позвонит курьер"]']
    DALEE_BUTTON = [By.XPATH, '//button[text()="Далее"]']
    DELIVERY_TIME_FIELD = [By.XPATH, '//input[@placeholder="* Когда привезти самокат"]']
    RENT_TIME_FIELD = [By.CLASS_NAME, 'Dropdown-arrow']
    COLOR_FIELD_BLACK = [By.XPATH, '//input[@id="black"]']
    COLOR_FIELD_GREY = [By.XPATH, '//input[@id="grey"]']
    COMMENT_FIELD = [By.XPATH, '//input[@placeholder="Комментарий для курьера"]']
    CONFIRM_BUTTON = [By.XPATH, '//button[text()="Да"]']
    ORDER_IS_OK_TEXT = [By.XPATH, '//div[text()="Заказ оформлен" and @class = "Order_ModalHeader__3FDaJ"]']
    STATUS_BUTTON = [By.XPATH, '//button[text()="Посмотреть статус"]']
    YANDEX_LOGO = [By.CLASS_NAME, "Header_LogoYandex__3TSOI"]
    SAMOKAT_LOGO = [By.CLASS_NAME, "Header_LogoScooter__3lsAR"]
    DZEN_LOCATOR = [By.CLASS_NAME, 'dzen-layout--navigation-tab__text-2g']
    