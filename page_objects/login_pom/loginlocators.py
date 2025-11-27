from selenium.webdriver.common.by import By


class LoginPageLocators:
    USERNAME_INPUT = (By.XPATH, '//*[@id="modal-body"]/form[1]/div/div[1]/input')
    PASSWORD_INPUT = (By.XPATH, '//*[@id="modal-body"]/form[1]/div/div[2]/input')
    LOGIN_BUTTON = (By.XPATH, '/html/body/header/div[2]/div/div[3]/ul/li[2]/button')
    LOGIN_BUTTON_SUBMIT = (By.XPATH, '//*[@id="modal-body"]/form[1]/div/div[4]/button')

