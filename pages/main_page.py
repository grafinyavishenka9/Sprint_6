import allure
from pages.base_page import BasePage

class MainPage(BasePage):

    @allure.step('Кликнуть по кнопке "да все привыкли", чтобы принять cookie, если она существует')
    def accept_cookie(self,locator):
        if not self.is_element_not_present(locator):
            self.click_on_element(locator)   
       
    @allure.step('Кликнуть по элементу в "Вопросы о важном"')
    def select_and_click_question(self,locator):
        self.click_on_element(locator)   

    @allure.step('Проверяем содержимое ответа')
    def check_answer_text(self, locator):
        result = self.driver.find_element(*locator).text
        return result
    
    def check_faq(self,faq_question_locator,faq_answer_locator):
        self.select_and_click_question(faq_question_locator)
        return self.check_answer_text(faq_answer_locator)
    