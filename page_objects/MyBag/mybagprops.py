from page_objects.MyBag.mybaglocators import MyBagLocators

class MyBagProps(MyBagLocators):
    @property
    def bag_icon(self):
        return self.driver.find_element(*mybaglocators.mybagicon)

    def checkout_button(self):
        return self.driver.find_element(*mybaglocators.checkout)