from selenium.webdriver.common.by import By


class PageLogin(object):

    """登录页面类"""

    def __init__(self):
        self.username = (By.ID,"keywords")
        self.password = (By.ID,"password")
        self.login_button = (By.ID,"login-btn")