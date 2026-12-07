
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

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

        # 用户名为空提示
        self.username_error = (
            By.XPATH,
            "//input[@placeholder='请输入用户名']"
            "/ancestor::div[contains(@class,'el-form-item')][1]"
            "//div[contains(@class,'el-form-item__error')]"
        )

        # 密码为空提示
        self.password_error = (
            By.XPATH,
            "//input[@placeholder='请输入密码']"
            "/ancestor::div[contains(@class,'el-form-item')][1]"
            "//div[contains(@class,'el-form-item__error')]"
        )

        # 登录失败提示
        self.login_error = (
            By.CSS_SELECTOR,
            ".el-message__content"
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

        if username:
            element.send_keys(username)

    def input_password(self, password):
        """输入密码"""
        element = self.wait.until(
            EC.visibility_of_element_located(self.password)
        )
        element.clear()

        if password:
            element.send_keys(password)

    def click_login(self):
        """点击登录按钮"""
        self.wait.until(
            EC.element_to_be_clickable(self.login_button)
        ).click()

    def wait_slider_verify(self):
        """
        等待人工完成滑块验证码。

        点击登录后，如果出现滑块：
        1. 提示人工拖动滑块
        2. 等待滑块消失
        3. 验证完成后继续执行自动断言
        """

        print("\n等待滑块验证码...")

        try:
            # 最多等待10秒，检测验证码是否出现
            self.wait.until(
                lambda driver: any(
                    element.is_displayed()
                    for element in driver.find_elements(*self.verify_box)
                )
            )

        except TimeoutException:
            # 没有出现验证码，继续后续测试
            print("未检测到滑块验证码")
            return False

        print("\n检测到滑块验证码！")
        print("请手动拖动滑块完成验证，程序正在等待...")

        # 最多等待180秒，直到验证码消失
        WebDriverWait(self.driver, 180).until(
            EC.invisibility_of_element_located(self.verify_box)
        )

        print("滑块验证完成，继续执行自动化测试！")
        return True

    def login(self, username, password):
        """执行登录"""

        self.input_username(username)
        self.input_password(password)

        self.click_login()

        # 如果出现验证码，等待人工完成
        self.wait_slider_verify()

    def get_username_error(self):
        """获取账号输入框错误提示"""
        try:
            return self.wait.until(
                EC.visibility_of_element_located(
                    self.username_error
                )
            ).text
        except TimeoutException:
            return ""

    def get_password_error(self):
        """获取密码输入框错误提示"""
        try:
            return self.wait.until(
                EC.visibility_of_element_located(
                    self.password_error
                )
            ).text
        except TimeoutException:
            return ""

    def get_login_error(self):
        """获取登录失败提示"""

        try:
            element = WebDriverWait(
                self.driver, 15
            ).until(
                EC.visibility_of_element_located(
                    self.login_error
                )
            )

            return element.text

        except TimeoutException:
            return ""

    def is_login_success(self):
        """判断是否进入后台首页"""

        try:
            self.wait.until(
                lambda driver: "/home" in driver.current_url
            )
            return True

        except TimeoutException:
            return False

    def is_still_login_page(self):
        """判断是否仍然停留在登录页面"""

        return "/login" in self.driver.current_url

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

        except TimeoutException:
            return False
