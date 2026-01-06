import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By

class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @allure.step("Подождать видимости элемента")
    def wait_for_element_visibility(self, locator, timeout=30):
        return WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))

    @allure.step("Кликнуть на элемент")
    def click_on_element(self, locator, timeout=10):
        element = self.wait_for_element_visibility(locator, timeout)
        element.click()

    @allure.step("Ввести текст в поле ввода")
    def send_keys_to_input(self, locator, keys, timeout=10):
        element = self.wait_for_element_visibility(locator, timeout)
        element.clear()
        element.send_keys(keys)

    @allure.step("Получить текст элемента")
    def get_text_on_element(self, locator, timeout=10):
        element = self.wait_for_element_visibility(locator, timeout)
        return element.text

    @allure.step("Подождать и проверить, что атрибут элемента содержит текст")
    def wait_for_attribute(self, locator, attribute, value, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.text_to_be_present_in_element_attribute(locator, attribute, value)
        )
    
    @allure.step("Элемент отсутствует на странице")
    def is_element_not_present(self, locator, timeout=10):
        try:
            WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
            return False
        except:
            return True
        
    @allure.step("Выбрать элемент из выпадающего списка")
    def select_element_from_dropdown(self, locator, data, timeout=10):
        element = self.wait_for_element_visibility(locator, timeout)
        element.send_keys(data)
        element.send_keys(Keys.DOWN)
        element.send_keys(Keys.ENTER)

    @allure.step("Выбрать элемент из списка сроков аренды")
    def select_rental_period(self, locator, data, timeout=10):
        element = self.wait_for_element_visibility(locator, timeout)
        element.click()
        periods = self.driver.find_elements(By.CLASS_NAME, 'Dropdown-menu')
        for per in periods:
            if data in per.text:
                per.click()
                
    @allure.step("Выбрать цвет самоката")
    def select_color(self, locator, data, timeout=10):
        element = self.wait_for_element_visibility(locator, timeout)
        element.click()

    @allure.step('Получить URL Самоката')
    def url_samokat(self):
        return self.driver.current_url
    
    @allure.step('Получить URL Дзена')
    def url_dzen(self,locator):
        self.driver.switch_to.window(self.driver.window_handles[-1])
        WebDriverWait(self.driver, timeout=60).until(EC.presence_of_element_located(locator))
        return self.driver.current_url
    
    @allure.step('Проверяем содержимое ответа')
    def check_answer_text(self, locator):
        result = self.driver.find_element(*locator).text
        return result
    
    @allure.step('Кликнуть по кнопке "да все привыкли", чтобы принять cookie, если она существует')
    def accept_cookie(self,locator):
        if not self.is_element_not_present(locator):
            self.click_on_element(locator)
