from page_objects.login_pom.loginlocators import LoginPageLocators

class  LoginPageProperties(LoginPageLocators):

    @property
    def username_input(self):
        return self.driver.find_element(*LoginPageLocators.USERNAME_INPUT)

    @property
    def password_input(self):
        return self.driver.find_element(*LoginPageLocators.PASSWORD_INPUT)

    @property
    def login_button(self):
        return self.driver.find_element(*LoginPageLocators.LOGIN_BUTTON)

    @property
    def login_button_submit(self):
        return self.driver.find_element(*LoginPageLocators.LOGIN_BUTTON_SUBMIT)