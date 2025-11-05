import time

from pom.LoginPage import LoginPage
from pom.InventoryPage import Inventory
import openpyxl
import os

class Test_Scenario3:
    Username = "standard_user"
    Password = "secret_sauce"
    text_file_path = "testData/data.txt"


    def test_data_extract(self, setup):
        self.driver = setup

        #User Login
        self.login = LoginPage(self.driver)
        self.login.Enter_UserName(self.Username)
        self.login.Enter_Password(self.Password)
        self.login.Click_button()
        time.sleep(5)

        # Capturing data from web element
        self.inventory = Inventory(self.driver)
        product_name = self.inventory.ProductName()
        Product_desc = self.inventory.Product_Desc()

        # Writing a captured data in text fle
        f = open(self.text_file_path, "r+")
        f.write(product_name+"\n")
        f.write(Product_desc)
        f.close()
        self.driver.close()






