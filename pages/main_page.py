import allure
from pages.base_page import BasePage

class MainPage(BasePage):     
       
    @allure.step('Кликнуть по элементу в "Вопросы о важном"')
    def select_and_click_question(self,locator):
        self.click_on_element(locator)   
  
    @allure.step('Проверить содержимое ответа в "Вопросы о важном"')
    def check_faq(self,faq_question_locator,faq_answer_locator):
        self.select_and_click_question(faq_question_locator)
        return self.check_answer_text(faq_answer_locator)
    