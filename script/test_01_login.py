
import pytest

from config import USERNAME, PASSWORD
from tools import Tools
from lx.page_login import PageLogin


class TestLogin:
    """登录测试类"""

    def setup_method(self):
        """前置操作：打开浏览器"""
        self.driver = Tools.get_driver()
        self.page = PageLogin(self.driver)

    def teardown_method(self):
        """后置操作：关闭浏览器"""
        Tools.quit_driver()

    def test_01_login_success(self):
        """测试登录成功及退出登录"""

        # 1. 打开登录页面
        self.page.open_login_page()

        # 2. 输入正确账号密码并登录
        self.page.login(USERNAME, PASSWORD)

        # 3. 断言登录成功
        assert self.page.is_login_success(), \
            "登录失败，未进入后台首页"

        print("登录成功，已进入后台首页")

        # 4. 执行退出登录
        self.page.logout()

        # 5. 断言退出成功
        assert self.page.is_logout_success(), \
            "退出登录失败"

        print("退出登录成功，已返回登录页面")

    def test_02_username_empty(self):
        """测试账号为空"""

        self.page.open_login_page()

        # 账号为空，密码正确
        self.page.login("", PASSWORD)

        # 断言账号不能为空
        error = self.page.get_username_error()

        assert error == "账号不能为空", \
            f"账号为空提示错误，实际提示：{error}"

        print("账号为空测试通过")

    def test_03_password_empty(self):
        """测试密码为空"""

        self.page.open_login_page()

        # 账号正确，密码为空
        self.page.login(USERNAME, "")

        # 断言密码不能为空
        error = self.page.get_password_error()

        assert error == "密码不能为空", \
            f"密码为空提示错误，实际提示：{error}"

        print("密码为空测试通过")

    def test_04_username_error(self):
        """测试账号错误"""

        self.page.open_login_page()

        # 输入错误账号和正确密码
        self.page.login("wrong_username_123", PASSWORD)

        # 人工完成滑块后，自动获取错误提示
        error = self.page.get_login_error()

        # 断言登录失败提示
        assert "密码不正确" in error, \
            f"账号错误提示不正确，实际提示：{error}"

        # 断言仍然停留在登录页面
        assert self.page.is_still_login_page(), \
            "账号错误，系统却进入了后台首页"

        print("账号错误测试通过，提示：", error)

    def test_05_password_error(self):
        """测试密码错误"""

        self.page.open_login_page()

        # 输入正确账号和错误密码
        self.page.login(USERNAME, "wrong_password_123")

        # 人工完成滑块后，自动获取错误提示
        error = self.page.get_login_error()

        # 断言登录失败提示
        assert "密码不正确" in error, \
            f"密码错误提示不正确，实际提示：{error}"

        # 断言仍然停留在登录页面
        assert self.page.is_still_login_page(), \
            "密码错误，系统却进入了后台首页"

        print("密码错误测试通过，提示：", error)


if __name__ == "__main__":
    pytest.main(["-v", "-s", "test_login.py"])
