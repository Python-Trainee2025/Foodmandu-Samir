from page_objects.login_pom.loginprop import LoginPageProperties

class LoginPage(LoginPageProperties):
    def __init__(self, driver):
        self.driver = driver

    def login(self,username,password):
        self.login_button.click()
        self.username_input.send_keys(username)
        self.password_input.send_keys(password)
        self.login_button_submit.click()
