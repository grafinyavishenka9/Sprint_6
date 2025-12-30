import allure
from pages.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class OrderPage(BasePage):

    @allure.step('Кликнуть по кнопке "да все привыкли", чтобы принять cookie, если она существует')
    def accept_cookie(self,locator):
        if not self.is_element_not_present(locator):
            self.click_on_element(locator)

    @allure.step('Кликнуть по кнопке "Заказать"')
    def click_order_button(self,locator):
        self.click_on_element(locator)

    @allure.step('Кликнуть по кнопке "Далее"')
    def click_dalee_button(self,locator):
        self.click_on_element(locator)

    @allure.step('Кликнуть по кнопке "Да"')
    def click_confirm_button(self,locator):
        self.click_on_element(locator)

    @allure.step('Кликнуть по кнопке "Посмотреть статус"')
    def click_status_button(self,locator):
        self.click_on_element(locator)

    @allure.step('Кликнуть по логотипу "Яндекс"')
    def click_yandex_logo(self,locator):
        self.click_on_element(locator)

    @allure.step('Кликнуть по логотипу "Самокат"')
    def click_samokat_logo(self,locator):
        self.click_on_element(locator)

    @allure.step('Получить текст об успешном оформлении заказа')
    def get_order_is_ok_text(self,locator):
        return self.get_text_on_element(locator)

    @allure.step('Ввести данные в поле "Имя"')
    def add_data_into_field_name(self, locator, data):
        self.send_keys_to_input(locator, data)   

    @allure.step('Ввести данные в поле "Фамилия"')
    def add_data_into_field_surname(self, locator, data):
        self.send_keys_to_input(locator, data)   

    @allure.step('Ввести данные в поле "Адрес"')
    def add_data_into_field_address(self, locator, data):
        self.send_keys_to_input(locator, data)

    @allure.step('Ввести данные в поле "Метро"')
    def add_data_into_field_metro(self, locator, data):
        self.select_element_from_dropdown(locator, data)

    @allure.step('Ввести данные в поле "Номер телефона"')
    def add_data_into_field_phone(self, locator, data):
        self.send_keys_to_input(locator, data)

    @allure.step('Ввести данные в поле "Когда привезти самокат"')
    def add_data_into_field_delivery_time(self, locator, data):
        self.select_element_from_dropdown(locator, data)

    @allure.step('Ввести данные в поле "Срок аренды"')
    def add_data_into_field_rent_time(self, locator, data):
        self.select_rental_period(locator, data)
    
    @allure.step('Ввести данные в поле "Цвет самоката"')
    def add_data_into_field_color(self, locator, data):
        self.select_color(locator, data)

    @allure.step('Ввести данные в поле "Комментарий для курьера"')
    def add_data_into_field_comment(self, locator, data):
        self.send_keys_to_input(locator, data)

    @allure.step('Получить URL Самоката')
    def url_samokat(self):
        return self.driver.current_url
    
    @allure.step('Получить URL Дзена')
    def url_dzen(self,locator):
        self.driver.switch_to.window(self.driver.window_handles[-1])
        WebDriverWait(self.driver, timeout=60).until(EC.presence_of_element_located(locator))
        return self.driver.current_url

    def check_order(self, locator1, locator2, locator3, locator4, locator5, locator6, locator7, locator8, locator9, locator10, locator11, locator12, locator13, data2, data3, data4, data5, data6, data8, data9, data10, data11):
        self.click_order_button(locator1)
        self.add_data_into_field_name(locator2, data2)
        self.add_data_into_field_surname(locator3, data3)
        self.add_data_into_field_address(locator4, data4)
        self.add_data_into_field_metro(locator5, data5)
        self.add_data_into_field_phone(locator6, data6)
        self.click_dalee_button(locator7)
        self.add_data_into_field_delivery_time(locator8, data8)
        self.add_data_into_field_rent_time(locator9, data9)
        self.add_data_into_field_color(locator10, data10)
        self.add_data_into_field_comment(locator11, data11)
        self.click_order_button(locator12)
        self.click_confirm_button(locator13)
   