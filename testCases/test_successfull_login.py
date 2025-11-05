import time
from pom.LoginPage import LoginPage
from pom.InventoryPage import Inventory
import os

# Verifying App logo exist after successfully logged-in
class Test_Login_Successfully:
    userName = "standard_user"
    password = "secret_sauce"
    App_logo_text = "Swag Labs"

    def test_LoginUser(self, setup):
        self.driver = setup

        # Entering login details
        self.lp = LoginPage(self.driver)
        self.lp.Enter_UserName(self.userName)
        self.lp.Enter_Password(self.password)
        self.lp.Click_button()

        # Screenshot capturing on successfully login
        self.driver.save_screenshot(os.getcwd()+"\\screenshot\\loginSuccessful.png")

        self.inventory = Inventory(self.driver)
        expected_text = self.inventory.ConfirmLogo()

        # Validating the logo text value
        if expected_text == self.App_logo_text:
            print("App Logo is Exist")
        else:
            print("App Logo is not exist")

        time.sleep(5)
        self.driver.close()







