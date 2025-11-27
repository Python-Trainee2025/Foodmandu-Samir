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
        time.sleep(5)

        # login
        login.login(username='finalprojectsamir@gmail.com', password=1234567890)
        time.sleep(15)

        home = Homepage(self.driver)

        home.login_sendkeys()

        time.sleep(10)