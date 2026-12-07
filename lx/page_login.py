"""登录页面对象：只封装登录相关操作。"""
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config import LOGIN_URL, WAIT_TIMEOUT


class PageLogin:
    # 多组候选定位器，适配页面属性命名差异
    USERNAME_LOCATORS = (
        (By.CSS_SELECTOR, "input[autocomplete='username']"),
        (By.CSS_SELECTOR, "input[name='username']"),
        (By.CSS_SELECTOR, "input[placeholder*='用户名']"),
        (By.CSS_SELECTOR, "input[placeholder*='账号']"),
        (By.CSS_SELECTOR, "input[type='text']"),
    )
    PASSWORD_LOCATORS = (
        (By.CSS_SELECTOR, "input[autocomplete='current-password']"),
        (By.CSS_SELECTOR, "input[name='password']"),
        (By.CSS_SELECTOR, "input[placeholder*='密码']"),
        (By.CSS_SELECTOR, "input[type='password']"),
    )
    LOGIN_BUTTON_LOCATORS = (
        (By.XPATH, "//button[normalize-space()='登录']"),
        (By.XPATH, "//*[self::button or self::span or self::div][normalize-space()='登 录']"),
        (By.CSS_SELECTOR, "button[type='submit']"),
        (By.CSS_SELECTOR, ".login-btn"),
    )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, WAIT_TIMEOUT)

    def open(self):
        self.driver.get(LOGIN_URL)
        self.wait.until(lambda d: d.execute_script("return document.readyState") == "complete")
        return self

    def _find_visible(self, locators, element_name):
        last_error = None
        for locator in locators:
            try:
                return self.wait.until(EC.visibility_of_element_located(locator))
            except Exception as exc:
                last_error = exc
        raise AssertionError(f"无法定位{element_name}，请根据实际页面 DOM 调整定位器。") from last_error

    def input_username(self, username):
        element = self._find_visible(self.USERNAME_LOCATORS, "用户名输入框")
        element.clear()
        element.send_keys(username)
        return self

    def input_password(self, password):
        element = self._find_visible(self.PASSWORD_LOCATORS, "密码输入框")
        element.clear()
        element.send_keys(password)
        return self

    def click_login(self):
        self._find_visible(self.LOGIN_BUTTON_LOCATORS, "登录按钮").click()
        return self

    def login(self, username, password):
        """输入账号、密码并点击登录。"""
        return self.input_username(username).input_password(password).click_login()

    def is_login_form_visible(self):
        for locator in self.PASSWORD_LOCATORS:
            for element in self.driver.find_elements(*locator):
                if element.is_displayed():
                    return True
        return False

    def wait_login_success(self):
        """等待登录表单消失，作为登录成功的初步判断。"""
        try:
            self.wait.until(lambda d: not self.is_login_form_visible())
            return True
        except Exception:
            return False
