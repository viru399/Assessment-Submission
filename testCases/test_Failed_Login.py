import time

from pom.LoginPage import LoginPage
from pom.InventoryPage import Inventory
import os
import pytest

class Test_Login_failed:
    username = "locked_out_user"
    password = "secret_sauce"
    act_error_message = "Epic sadface: Sorry, this user has been locked out."

    def test_Login_failed(self, setup):
        self.driver = setup

        # Entering login details
        self.lp = LoginPage(self.driver)
        self.lp.Enter_UserName(self.username)
        self.lp.Enter_Password(self.password)
        self.lp.Click_button()
        self.driver.save_screenshot(os.getcwd() + "\\screenshot\\Error-Message.png")

        # Capturing expected error message
        exp_error_message = self.lp.Login_Failed_message()

        # Validating the Login Failed error message
        if exp_error_message == self.act_error_message:
            print("Error Message is showing as expected")
        else:
            print("Error message does not matched")

        time.sleep(3)
        self.driver.close()