import time

from page_objects.homepage_search import homepage
from setup.basetest import BaseTest

class TestLoginPOM(BaseTest):
    def test_homepage(self):
        time.sleep(5)