import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from curl import *


@pytest.fixture()
def driver():
    firefox_options = Options()
    #firefox_options.add_argument('--headless')
    browser  = webdriver.Chrome(options=firefox_options)
    browser.get(main_site_url)
    yield browser
    browser.quit()
   