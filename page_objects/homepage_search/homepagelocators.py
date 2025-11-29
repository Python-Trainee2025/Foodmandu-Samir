from selenium.webdriver.common.by import By

class HomePageLocators:
    # SEARCH_INPUT = (By.XPATH, '/html/body/div[2]/section[1]/div[1]/div/div/div/div[1]/input')
    SEARCH_INPUT = (By.XPATH, "//div/input[@type='search']") #shorten xpaths into this so that it's easier


    # FIND_RESTAURANT_BUTTON = (By.XPATH,'/html/body/div[2]/section[1]/div[1]/div/div/div/div[2]/button/span')
    FIND_RESTAURANT_BUTTON = (By.XPATH,"//div//span[text()='Find Restaurants']")

    FILTER_DROPDOWN = (By.XPATH, '/html/body/div[2]/section[2]/div/div[1]/div/div/div[3]/div/div[2]/div/select')
    DISTANCE_OPTION = (By.XPATH, '/html/body/div[2]/section[2]/div/div[1]/div/div/div[3]/div/div[2]/div/select/option[1]')
    NARAYAN_DAI_KO_MOMO = (By.XPATH, '/html/body/div[2]/section[2]/div/div[2]/div[2]/div[1]/div[1]/div[1]/a/figure/img')
    CHICKEN_STEAM_MOMO = (By.XPATH, '/html/body/div[3]/section[3]/div[2]/div[1]/div/div[2]/div[3]/div[2]/ul/li[2]/div[2]/a/span')
    CHICKEN_STEAM_MOMO_INCREMENT = (By.XPATH,'/html/body/div[1]/div/div/div/div[4]/div/div[1]/div/div[2]/button/span[3]')
    ADD_TO_BAG = (By.XPATH, '/html/body/div[1]/div/div/div/div[4]/div/div[2]/button')
    CLOSE_ORDER_POPUP = (By.XPATH, '/html/body/div[1]/div/div/div/div[1]')
    VIEW_BAG = (By.XPATH, '/html/body/div[3]/section[3]/div[2]/div[1]/div/div[5]/div[2]/span[2]')
    REMOVE_ITEM_MOMO = (By.XPATH,'//*[@id="modal-body"]/div/div/div/div[1]/div/table/tbody/tr/td[3]/div[2]/div/a/span')