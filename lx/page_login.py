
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

        # 表单错误提示
        self.form_error = (
            By.CSS_SELECTOR,
            ".el-form-item__error"
        )

        # 登录失败消息提示
        self.message_error = (
            By.CSS_SELECTOR,
            ".el-message--error .el-message__content"
        )

        # 右上角用户头像
        # 根据实际页面 DOM：button.dropList
        self.user_avatar = (
            By.CSS_SELECTOR,
            "button.dropList[aria-haspopup='menu']"
        )

        # 退出登录菜单
        self.logout_button = (
            By.XPATH,
            "//li[contains(@class,'el-dropdown-menu__item') "
            "and normalize-space(.)='退出登录']"
        )

    def open_login_page(self):
        """打开登录页面"""
        self.driver.get(LOGIN_URL)

        self.wait.until(
            EC.visibility_of_element_located(self.username)
        )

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
        """等待人工完成滑块验证码"""

        # 等待滑块出现，或者登录失败消息出现
        try:
            self.wait.until(
                lambda driver:
                any(
                    element.is_displayed()
                    for element in driver.find_elements(*self.verify_box)
                )
                or any(
                    element.is_displayed()
                    for element in driver.find_elements(*self.message_error)
                )
            )
        except Exception:
            return

        # 判断滑块是否显示
        elements = self.driver.find_elements(*self.verify_box)

        if not any(element.is_displayed() for element in elements):
            return

        print("\n检测到滑块验证码！")
        print("请在浏览器中手动拖动滑块完成验证，程序正在等待……")

        # 最长等待180秒，由人工完成验证
        WebDriverWait(self.driver, 180).until(
            EC.invisibility_of_element_located(self.verify_box)
        )

        print("滑块验证完成，继续执行自动化测试！")

    def login(self, username, password):
        """执行登录操作"""

        self.input_username(username)
        self.input_password(password)

        self.click_login()

        # 如果出现滑块，等待人工完成
        self.wait_slider_verify()

    def get_form_errors(self):
        """获取页面表单错误提示"""

        elements = self.driver.find_elements(*self.form_error)

        return [
            element.text.strip()
            for element in elements
            if element.is_displayed() and element.text.strip()
        ]

    def get_login_error(self):
        """获取登录失败提示"""

        return self.wait.until(
            EC.visibility_of_element_located(self.message_error)
        ).text.strip()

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

        # 1. 点击右上角用户头像
        avatar = self.wait.until(
            EC.element_to_be_clickable(self.user_avatar)
        )
        avatar.click()

        print("已点击右上角用户头像")

        # 2. 等待退出登录菜单出现
        logout = self.wait.until(
            EC.visibility_of_element_located(self.logout_button)
        )

        # 3. 点击退出登录
        self.wait.until(
            EC.element_to_be_clickable(self.logout_button)
        ).click()

        print("已点击退出登录")

        # 4. 等待跳转到登录页面
        self.wait.until(
            lambda driver: "/login" in driver.current_url
        )

        # 5. 确认用户名输入框重新显示
        self.wait.until(
            EC.visibility_of_element_located(self.username)
        )

        print("退出登录成功，已返回登录页面")

    def is_logout_success(self):
        """判断退出登录是否成功"""

        try:
            # 判断 URL 是否返回登录页面
            if "/login" not in self.driver.current_url:
                return False

            # 判断用户名输入框是否显示
            return self.wait.until(
                EC.visibility_of_element_located(self.username)
            ).is_displayed()

        except Exception:
            return False
