import pytest
from selenium.webdriver.support.wait import WebDriverWait

from saucePages.LoginPage import LoginPage
from conftest import BaseUrl, Username, Password

@pytest.mark.usefixtures("browser_setup")
class Test_login:
    def setup_class(self):
        self.driver.get(BaseUrl)
        #WebDriverWait(self.driver, 5).until(EC.presence_of_element_located(By.ID,"login-button"))
        self.loginPage = LoginPage(self.driver)

    def test_validLogin(self):
        self.loginPage.login(Username, Password)

    def teardown_class(self):
        # No need to quit here, fixture handles it
        pass