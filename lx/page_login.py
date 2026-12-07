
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

        # 滑块验证码
        self.verify_box = (
            By.CSS_SELECTOR,
            ".verify-content.verify-con"
        )

        # 右上角用户头像
        self.user_avatar = (
            By.CSS_SELECTOR,
            "div.dropList[role='button']"
        )

        # 退出登录菜单
        self.logout_button = (
            By.XPATH,
            "//li[contains(@class,'el-dropdown-menu__item')"
            " and normalize-space()='退出登录']"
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

        if not any(element.is_displayed() for element in elements):
            return

        print("\n检测到滑块验证码，请手动拖动滑块完成验证！")

        WebDriverWait(self.driver, 180).until(
            EC.invisibility_of_element_located(self.verify_box)
        )

        print("滑块验证完成！")

    def login(self, username, password):
        """执行登录"""
        self.input_username(username)
        self.input_password(password)

        self.click_login()

        # 登录时如果出现验证码，等待人工完成
        self.wait_slider_verify()

    def is_login_success(self):
        """判断是否进入后台首页"""
        try:
            self.wait.until(
                lambda driver: "/home" in driver.current_url
            )
            return True
        except Exception:
            return False

    def logout(self):
        """退出登录"""

        # 点击右上角头像
        avatar = self.wait.until(
            EC.element_to_be_clickable(self.user_avatar)
        )
        avatar.click()

        # 点击退出登录
        logout = self.wait.until(
            EC.element_to_be_clickable(self.logout_button)
        )
        logout.click()

        print("已点击退出登录")

        # 等待返回登录页面
        self.wait.until(
            EC.visibility_of_element_located(self.username)
        )

    def is_logout_success(self):
        """判断退出登录是否成功"""
        try:
            return self.wait.until(
                EC.visibility_of_element_located(self.username)
            ).is_displayed()
        except Exception:
            return False
