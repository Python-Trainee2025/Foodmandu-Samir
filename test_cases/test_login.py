import time
import logging
import pytest

from page_objects.homepage_search.homepage import Homepage
from page_objects.login_pom.loginpage import LoginPage
from setup.basetest import BaseTest


class TestLoginPom(BaseTest):
    def test_demo(self):
        login = LoginPage(self.driver)

        self.open_url("https://www.foodmandu.com/")
        logging.info("page opened")
        #add logs similar to this after each main step so that it's easier to debug at which step it failed and the reports are also clear

        time.sleep(5)

        # login
        login.login(username='finalprojectsamir@gmail.com', password=1234567890)
        time.sleep(3)

        home = Homepage(self.driver)

        home.item_verification()

        time.sleep(10)