from page_objects.MyBag.mybagprops import MyBagProps

def MyBagPage(mybagprops):
    def __init__(self,driver):
        self.driver = driver

    def mybag(self):
        self.bag_icon.click()
        self.checkout_button.click()



