import allure
import pytest
from pages.order_page import OrderPage
from data import Credentials
from locators.order_page_locators import *
from curl import *
from selenium.webdriver.firefox.options import Options

class TestOrder:

    @allure.title('Тест заказа самоката')
    @pytest.mark.parametrize('params',[[OrderPageLocators.UPPER_ORDER_BUTTON,
                                       OrderPageLocators.NAME_FIELD,
                                       OrderPageLocators.SURNAME_FIELD,
                                       OrderPageLocators.ADDRESS_FIELD,
                                       OrderPageLocators.METRO_FIELD,
                                       OrderPageLocators.PHONE_FIELD,
                                       OrderPageLocators.DALEE_BUTTON,
                                       OrderPageLocators.DELIVERY_TIME_FIELD,
                                       OrderPageLocators.RENT_TIME_FIELD,
                                       OrderPageLocators.COLOR_FIELD_BLACK,
                                       OrderPageLocators.COMMENT_FIELD,
                                       OrderPageLocators.LOWER_ORDER_BUTTON,
                                       OrderPageLocators.CONFIRM_BUTTON,
                                       *Credentials.first_credentials
                                       ],
                                       [OrderPageLocators.LOWER_ORDER_BUTTON,
                                       OrderPageLocators.NAME_FIELD,
                                       OrderPageLocators.SURNAME_FIELD,
                                       OrderPageLocators.ADDRESS_FIELD,
                                       OrderPageLocators.METRO_FIELD,
                                       OrderPageLocators.PHONE_FIELD,
                                       OrderPageLocators.DALEE_BUTTON,
                                       OrderPageLocators.DELIVERY_TIME_FIELD,
                                       OrderPageLocators.RENT_TIME_FIELD,
                                       OrderPageLocators.COLOR_FIELD_GREY,
                                       OrderPageLocators.COMMENT_FIELD,
                                       OrderPageLocators.LOWER_ORDER_BUTTON,
                                       OrderPageLocators.CONFIRM_BUTTON,
                                       *Credentials.second_credentials                                       
                                       ]
                                       ] )
    def test_order(self, driver, params):
        order_page = OrderPage(driver)
        order_page.accept_cookie(OrderPageLocators.COOKIE_BUTTON)
        order_page.check_order(*params)
        order_confirm_text = order_page.get_order_is_ok_text(OrderPageLocators.ORDER_IS_OK_TEXT)     
        assert "Заказ оформлен" in order_confirm_text
        
        

    @allure.title('Тест перехода по логотипу "Самокат"')
    def test_go_to_samokat_link(self,driver):
        order_page = OrderPage(driver)
        order_page.accept_cookie(OrderPageLocators.COOKIE_BUTTON)
        order_page.click_samokat_logo(OrderPageLocators.SAMOKAT_LOGO)
        samokat_url =  order_page.get_url_samokat()
        assert samokat_url == main_site_url

    @allure.title('Тест перехода по логотипу "Яндекс"')
    def test_go_to_samokat_link(self,driver):
        order_page = OrderPage(driver)
        order_page.click_yandex_logo(OrderPageLocators.YANDEX_LOGO)
        dzen_url =  order_page.get_url_dzen(OrderPageLocators.DZEN_LOCATOR)
        assert dzen_url == dzen_site_url
        