''''

not needed as driver setup done in basetest

'''

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import os
import base64
# import logging
# import pytest
#
# logger = logging.getLogger(__name__)
# @pytest.fixture(scope="function")
# def driver():
#     chrome_options = Options()
#
#     driver = webdriver.Chrome(options=chrome_options)
#
#     driver.maximize_window()
#     yield driver
#     driver.quit()