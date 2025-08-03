from selenium.webdriver.common.by import By


class login_admin_page:
    textbox_user_email_id = "Email"
    textbox_user_password_id = "Password"
    btn_login_xpath = "//button[@type='submit']"


    def __init__(self,driver):
        self.driver = driver


    def enter_username(self, username):
        self.driver.find_element(By.ID,self.textbox_user_email_id).clear()
        self.driver.find_element(By.ID, self.textbox_user_email_id).send_keys(username)

    def enter_password(self,password):
        self.driver.find_element(By.ID,self.textbox_user_password_id).clear()
        self.driver.find_element(By.ID,self.textbox_user_password_id).send_keys(password)

    def click_on_login(self):
        self.driver.find_element(By.XPATH,self.btn_login_xpath).click()



