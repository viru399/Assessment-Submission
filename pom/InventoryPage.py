from selenium.webdriver.common.by import By
from selenium import webdriver

class Inventory:
    app_logo_class = "app_logo"
    Product_name_xpath = '//div[contains(text(), "Sauce Labs Backpack")]'
    product_description_xpath = '//div[contains(text(), "carry.allTheThings()")]'

    def __init__(self, driver):
        self.driver = driver

    def ConfirmLogo(self):
        try:
            return self.driver.find_element(By.CLASS_NAME, self.app_logo_class).text
        except:
            None

    def ProductName(self):
        return self.driver.find_element(By.XPATH, self.Product_name_xpath).text

    def Product_Desc(self):
        return self.driver.find_element(By.XPATH, self.product_description_xpath).text
