"""登录页面对象：封装登录页元素定位、输入、点击和页面状态判断。"""
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

from config import LOGIN_URL, TIMEOUT, SLIDER_TIMEOUT


class PageLogin:
    """登录页面类"""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, TIMEOUT)

        self.username = (
            By.CSS_SELECTOR,
            "input.el-input__inner[placeholder='请输入用户名']"
        )
        self.password = (
            By.CSS_SELECTOR,
            "input.el-input__inner[placeholder='请输入密码']"
        )
        self.login_button = (By.CSS_SELECTOR, "button.login-btn")
        self.verify_box = (By.CSS_SELECTOR, ".verify-content.verify-con")
        self.form_error = (By.CSS_SELECTOR, ".el-form-item__error")
        self.message_error = (
            By.CSS_SELECTOR,
            ".el-message--error .el-message__content"
        )

    def open_login_page(self):
        """打开登录页面，注意必须访问 /login 路由。"""
        self.driver.get(LOGIN_URL)
        self.wait.until(EC.visibility_of_element_located(self.username))

    def input_username(self, username):
        element = self.wait.until(
            EC.visibility_of_element_located(self.username)
        )
        element.clear()
        if username:
            element.send_keys(username)

    def input_password(self, password):
        element = self.wait.until(
            EC.visibility_of_element_located(self.password)
        )
        element.clear()
        if password:
            element.send_keys(password)

    def click_login(self):
        self.wait.until(
            EC.element_to_be_clickable(self.login_button)
        ).click()

    def get_form_errors(self):
        """获取账号、密码输入框下方的前端校验提示。"""
        elements = self.driver.find_elements(*self.form_error)
        return [
            element.text.strip()
            for element in elements
            if element.is_displayed() and element.text.strip()
        ]

    def wait_slider_verify(self):
        """
        点击登录后检测滑块。
        如果页面表单已有“账号不能为空/密码不能为空”等提示，则不等待滑块。
        如果出现滑块，等待用户手工拖动，绝不自动绕过验证码。
        """
        # 空值校验属于前端表单校验，通常不会触发滑块。
        if self.get_form_errors():
            return

        try:
            WebDriverWait(self.driver, 5).until(
                lambda d: any(
                    item.is_displayed()
                    for item in d.find_elements(*self.verify_box)
                )
            )
        except TimeoutException:
            # 5 秒内没有出现滑块，按无滑块场景继续执行后续断言。
            return

        print("\\n检测到滑块验证码，请在浏览器中手动拖动滑块完成验证……")
        WebDriverWait(self.driver, SLIDER_TIMEOUT).until(
            EC.invisibility_of_element_located(self.verify_box)
        )
        print("滑块验证完成，继续执行测试。")

    def login(self, username, password):
        self.input_username(username)
        self.input_password(password)
        self.click_login()
        self.wait_slider_verify()

    def get_login_error(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.message_error)
        ).text.strip()

    def is_login_success(self):
        try:
            self.wait.until(lambda d: "/home" in d.current_url)
            return True
        except TimeoutException:
            return False

    def is_login_page(self):
        return "/login" in self.driver.current_url

    def is_logout_success(self):
        """退出后同时检查 URL 和账号输入框。"""
        try:
            if not self.is_login_page():
                return False
            return self.wait.until(
                EC.visibility_of_element_located(self.username)
            ).is_displayed()
        except TimeoutException:
            return False
