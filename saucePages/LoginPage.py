from selenium.webdriver.support.wait import WebDriverWait

from sauceHelper.selenium_helper import Selenium_Helper
from selenium.webdriver.common.by import By

class LoginPage(Selenium_Helper):

    userName = (By.XPATH, "//input[@id='username']")
    password = (By.XPATH, "//input[@id='password']")
    loginButton = (By.XPATH, "//input[@id='login-button']")

    def __init__(self,driver):
        super().__init__(driver)

    def login(self,username,password):
        wait = WebDriverWait(self.driver,10)
        self.webelement_enter(self.userName,username)
        self.webelement_enter(self.password,password)
        self.webelement_click(self.loginButton)
