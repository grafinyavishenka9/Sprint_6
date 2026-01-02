from selenium.webdriver.common.by import By


class OrderPageLocators:
    COOKIE_BUTTON = [By.ID, "rcc-confirm-button"]
    UPPER_ORDER_BUTTON = [By.XPATH, '//button[text()="Заказать" and contains(@class,"Button_Button__")]']
    LOWER_ORDER_BUTTON = [By.XPATH, '//button[text()="Заказать" and contains(@class,"Button_Button__") and contains(@class,"Button_Middle__")]']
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
    ORDER_IS_OK_TEXT = [By.XPATH, '//div[text()="Заказ оформлен" and contains(@class,"Order_ModalHeader__")]']
    STATUS_BUTTON = [By.XPATH, '//button[text()="Посмотреть статус"]']
    YANDEX_LOGO = [By.XPATH, '//a[contains(@class,"Header_LogoYandex__")]']
    SAMOKAT_LOGO = [By.XPATH, '//a[contains(@class,"Header_LogoScooter__")]']
    DZEN_LOCATOR = [By.CLASS_NAME, 'dzen-layout--navigation-tab__text-2g']
