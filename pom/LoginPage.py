from selenium.webdriver.common.by import By

class LoginPage:
    username_id = "user-name"
    password_id = "password"
    button_id = "login-button"
    error_message_xpath = '//h3[contains(text(), "Epic sadface")]'

    def __init__(self, driver):
        self.driver = driver

    def Enter_UserName(self, uname):
        self.driver.find_element(By.ID, self.username_id).send_keys(uname)

    def Enter_Password(self, pwd):
        self.driver.find_element(By.ID, self.password_id).send_keys(pwd)

    def Click_button(self):
        self.driver.find_element(By.ID, self.button_id).click()

    def Login_Failed_message(self):
        try:
            return self.driver.find_element(By.XPATH, self.error_message_xpath).text
        except:
            None