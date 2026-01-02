import allure
import pytest
from pages.main_page import MainPage
from data import AnswersText
from locators.main_page_locators import *
from curl import *


class TestFAQ:

    @allure.title('Тест ответов в "Вопросы о важном"')
    @allure.description('Проверка ответов в "Вопросы о важном" на главной странице')
    @pytest.mark.parametrize('faq_question_locator,faq_answer_locator,expected_answer_text',[[MainPageLocators.FAQ_QUESTION_1,MainPageLocators.FAQ_ANSWER_1, AnswersText.answers_text[0]],
                                                                        [MainPageLocators.FAQ_QUESTION_2,MainPageLocators.FAQ_ANSWER_2, AnswersText.answers_text[1]],
                                                                        [MainPageLocators.FAQ_QUESTION_3,MainPageLocators.FAQ_ANSWER_3, AnswersText.answers_text[2]],
                                                                        [MainPageLocators.FAQ_QUESTION_4,MainPageLocators.FAQ_ANSWER_4, AnswersText.answers_text[3]],
                                                                        [MainPageLocators.FAQ_QUESTION_5,MainPageLocators.FAQ_ANSWER_5, AnswersText.answers_text[4]],
                                                                        [MainPageLocators.FAQ_QUESTION_6,MainPageLocators.FAQ_ANSWER_6, AnswersText.answers_text[5]],
                                                                        [MainPageLocators.FAQ_QUESTION_7,MainPageLocators.FAQ_ANSWER_7, AnswersText.answers_text[6]],
                                                                        [MainPageLocators.FAQ_QUESTION_8,MainPageLocators.FAQ_ANSWER_8, AnswersText.answers_text[7]]])
    def test_faq(self,driver,faq_question_locator,faq_answer_locator,expected_answer_text):
        main_page = MainPage(driver)
        main_page.accept_cookie(MainPageLocators.COOKIE_BUTTON)
        answer_text = main_page.check_faq(faq_question_locator,faq_answer_locator)
        
        assert answer_text == expected_answer_text
        
