
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from config import LOGIN_URL, TIMEOUT


class PageLogin:
    """登录页面类"""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, TIMEOUT)

        # 用户名输入框
        self.username = (
            By.CSS_SELECTOR,
            "input.el-input__inner[placeholder='请输入用户名']"
        )

        # 密码输入框
        self.password = (
            By.CSS_SELECTOR,
            "input.el-input__inner[placeholder='请输入密码']"
        )

        # 登录按钮
        self.login_button = (
            By.CSS_SELECTOR,
            "button.login-btn"
        )

        # 滑块验证码容器
        self.verify_box = (
            By.CSS_SELECTOR,
            ".verify-content.verify-con"
        )

    def open_login_page(self):
        """打开登录页面"""
        self.driver.get(LOGIN_URL)

    def input_username(self, username):
        """输入用户名"""
        element = self.wait.until(
            EC.visibility_of_element_located(self.username)
        )
        element.clear()
        element.send_keys(username)

    def input_password(self, password):
        """输入密码"""
        element = self.wait.until(
            EC.visibility_of_element_located(self.password)
        )
        element.clear()
        element.send_keys(password)

    def click_login(self):
        """点击登录按钮"""
        self.wait.until(
            EC.element_to_be_clickable(self.login_button)
        ).click()

    def wait_slider_verify(self):
        """等待人工完成滑块验证码"""

        elements = self.driver.find_elements(*self.verify_box)

        # 验证码没有出现，直接继续
        if not any(element.is_displayed() for element in elements):
            return

        print("\n检测到滑块验证码，请在浏览器中手动拖动滑块完成验证！")

        # 最多等待180秒
        WebDriverWait(self.driver, 180).until(
            EC.invisibility_of_element_located(self.verify_box)
        )

        print("滑块验证完成，继续执行测试。")

    def login(self, username, password):
        """登录操作"""
        self.input_username(username)
        self.input_password(password)

        # 点击前检查是否已经出现验证码
        self.wait_slider_verify()

        self.click_login()

        # 点击后检查是否触发验证码
        self.wait_slider_verify()

    def is_login_success(self, old_url):
        """判断登录是否成功"""
        try:
            self.wait.until(
                EC.any_of(
                    EC.url_changes(old_url),
                    EC.invisibility_of_element_located(self.password)
                )
            )
            return True
        except Exception:
            return False
