

from selenium.webdriver.common.by import By

from base_pages.base_Admin_page import login_admin_page
from test_cases.conftest import setup
from utility.read_properties import Read_config
from utility.custom_logger import log_maker


class Test01_admin_login:
    admin_page_url = Read_config.read_url()
    username = Read_config.read_username()
    password = Read_config.read_password()
    invalid_username = Read_config.read_invalid_username()
    invalid_password = Read_config.read_invalid_password()
    logger =log_maker.log_gen()

    def test_title_verification(self,setup):
        self.logger.info("****************************test_title_verification*********************************")
        self.driver = setup
        self.driver.maximize_window()
        self.driver.get(self.admin_page_url)
        self.driver.implicitly_wait(5)
        title = self.driver.title
        expected_title ="nopCommerce demo store. Login"
        if title == expected_title:

            assert True
            self.driver.close()
        else:
            self.driver.save_screenshot(".//screenshots//nopCommerce-admin-login-screenshot.png")
            self.driver.close()
            assert False


    def test_admin_login(self,setup):
        self.driver = setup
        self.driver.maximize_window()
        self.driver.get(self.admin_page_url)
        self.lp_admin= login_admin_page(self.driver)
        self.lp_admin.enter_username(self.username)
        self.lp_admin.enter_password(self.password)
        self.lp_admin.click_on_login()
        title1 = self.driver.title
        print(title1)

        login_title = "Dashboard / nopCommerce administration"
        if title1 == login_title:
            assert True
            self.driver.close()

        else:
            self.driver.save_screenshot(".//screenshots//nopCommerce-admin-login-screenshot.png")
            self.driver.close()
            assert False

    def test_invalid_login(self,setup):
        self.driver = setup
        self.driver.maximize_window()
        self.driver.get(self.admin_page_url)
        self.driver.implicitly_wait(5)
        self.invalid_lp = login_admin_page(self.driver)
        self.invalid_lp.enter_username(self.invalid_username)
        self.invalid_lp.enter_password(self.invalid_password)
        self.invalid_lp.click_on_login()
        message = self.driver.find_element(By.XPATH,"//li").text
        expected_message = "No customer account found"
        if message==expected_message:
            assert True
            self.driver.close()

        else:
            self.driver.save_screenshot(".//screenshots//nopCommerce-admin-login-screenshot.png")
            self.driver.close()
            assert False







