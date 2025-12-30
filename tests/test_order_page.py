import allure
import pytest
from selenium import webdriver
from pages.order_page import OrderPage
from data import Credentials
from locators.order_page_locators import *
from curl import *
from selenium.webdriver.firefox.options import Options

class TestOrder:

    driver = None

    @classmethod
    def setup_class(cls):
        firefox_options = Options()
        #firefox_options.add_argument('--headless')
        cls.driver = webdriver.Firefox(options = firefox_options)

    @allure.title('Тест заказа самоката')
    @allure.description('Точка входа верхняя кнопка заказать')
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
    def test_order(self, params):
        self.driver.get(main_site_url)
        order_page = OrderPage(self.driver)
        order_page.accept_cookie(OrderPageLocators.COOKIE_BUTTON)
        order_page.check_order(*params)
        order_confirm_text = order_page.get_order_is_ok_text(OrderPageLocators.STATUS_BUTTON)
        order_page.click_status_button(OrderPageLocators.STATUS_BUTTON)
        order_page.click_samokat_logo(OrderPageLocators.SAMOKAT_LOGO)
        samokat_url =  order_page.url_samokat() 
        order_page.click_yandex_logo(OrderPageLocators.YANDEX_LOGO)
        dzen_url =  order_page.url_dzen(OrderPageLocators.DZEN_LOCATOR)        
        assert order_confirm_text == "Посмотреть статус"
        assert samokat_url == main_site_url
        assert dzen_url == dzen_site_url
        
    @classmethod
    def teardown_class(cls):
        cls.driver.quit() 
