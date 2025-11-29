from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from page_objects.homepage_search.homepagelocators import HomePageLocators

class HomePageProps(HomePageLocators):

    @property
    def search_bar(self):
        return self.driver.find_element(*HomePageLocators.SEARCH_INPUT)

    @property
    def find_restaurant(self):
        return  self.driver.find_element(*HomePageLocators.FIND_RESTAURANT_BUTTON)

    # @property
    # def filter_dropdown(self):
    #     return self.driver.find_element(*HomePageLocators.FILTER_DROPDOWN)

    @property
    def narayan_dai_ko_momo(self):
        return self.driver.find_element(*HomePageLocators.NARAYAN_DAI_KO_MOMO)

    @property
    def chicken_steam_momo(self):
        return self.driver.find_element(*HomePageLocators.CHICKEN_STEAM_MOMO)

    @property
    def chicken_steam_momo_increment(self):
        return self.driver.find_element(*HomePageLocators.CHICKEN_STEAM_MOMO_INCREMENT)

    @property
    def view_basket(self):

        wait = WebDriverWait(self.driver, 10)
        button = wait.until(EC.element_to_be_clickable((By.XPATH, "//div[contains(@class,'cart__restaurant-name')]//span[text()=' View Basket']"))) #use xpaths like this instead of absolute
        # button = wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/div[3]/section[3]/div[2]/div[1]/div/div[5]/div[2]/span[2]')))
        return button
        # return self.driver.find_element(*HomePageLocators.VIEW_BAG)

    # @property
    # def order_popup_close(self):
    #     return self.driver.find_element(*HomePageLocators.CLOSE_ORDER_POPUP)

    @property
    def chicken_steam_momo_add_to_bag(self):
        return self.driver.find_element(*HomePageLocators.ADD_TO_BAG)

    @property
    def view_bag(self):
        return self.driver.find_element(*HomePageLocators.VIEW_BAG)


    @property
    def remove_item(self):
        return self.driver.find_element(*HomePageLocators.REMOVE_ITEM_MOMO)
