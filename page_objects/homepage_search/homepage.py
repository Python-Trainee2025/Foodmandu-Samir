import logging
import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from page_objects.homepage_search.homepageprops import HomePageProps


class Homepage(HomePageProps):
    def __init__(self, driver):
        self.driver = driver


    def item_verification(self):
        '''
        add logging to the different steps
        '''
        self.search_bar.send_keys("Momo")
        logging.info('looking for item momo')
        self.find_restaurant.click()
        logging.info('restaurant found')
        time.sleep(5)
        # self.filter_dropdown.click()
        self.narayan_dai_ko_momo.click()
        time.sleep(5)
        logging.info('narayan dai ko momo found')
        self.chicken_steam_momo.click()
        logging.info('chicken steam momo found')
        self.chicken_steam_momo_increment.click()

        self.chicken_steam_momo_add_to_bag.click()
        wait = WebDriverWait(self.driver, 10)
        # button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button.submit"))
        self.view_basket.click()
        # self.view_bag.click()
        # self.remove_item.click()

# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from page_objects.homepage_search.homepageprops import HomePageProps
#
#
# class Homepage(HomePageProps):
#     def __init__(self, driver):
#         self.driver = driver
#         self.wait = WebDriverWait(driver, 15)
#
#     def login_sendkeys(self):
#         # Wait for search bar to be clickable
#         self.wait.until(EC.element_to_be_clickable(self.search_bar))
#         self.search_bar.send_keys("Momo")
#
#         self.wait.until(EC.element_to_be_clickable(self.find_restaurant))
#         self.find_restaurant.click()
#
#         self.wait.until(EC.element_to_be_clickable(self.narayan_dai_ko_momo))
#         self.narayan_dai_ko_momo.click()
#
#         self.wait.until(EC.element_to_be_clickable(self.chicken_steam_momo))
#         self.chicken_steam_momo.click()
#
#         self.wait.until(EC.element_to_be_clickable(self.chicken_steam_momo_increment))
#         self.chicken_steam_momo_increment.click()
#
#         # This is where it's failing - add wait AND scroll
#         add_to_bag = self.wait.until(EC.element_to_be_clickable(self.chicken_steam_momo_add_to_bag))
#         self.driver.execute_script("arguments[0].scrollIntoView(true);", add_to_bag)
#         self.wait.until(EC.element_to_be_clickable(self.chicken_steam_momo_add_to_bag))
#         add_to_bag.click()
#
#         self.wait.until(EC.element_to_be_clickable(self.view_bag))
#         self.view_bag.click()
#
#         self.wait.until(EC.element_to_be_clickable(self.remove_item))
#         self.remove_item.click()