from selenium.webdriver.common.by import By

class MyBagLocators:
    MYBAGICON = (By.XPATH, '/html/body/header/div[2]/div/div[3]/ul/li[4]/span[1]')
    CHECKOUT = (By.XPATH, '//*[@id="accordiongroup-346-8351-panel"]/div/tfoot/tr[9]/td/button')