
import pytest

from config import USERNAME, PASSWORD
from tools import Tools
from lx.page_login import PageLogin


class TestLoginFail:
    """登录失败测试类"""

    def setup_method(self):
        """前置操作：启动浏览器"""
        self.driver = Tools.get_driver()
        self.page = PageLogin(self.driver)

    def teardown_method(self):
        """后置操作：关闭浏览器"""
        Tools.quit_driver()

    def test_01_username_empty(self):
        """测试账号为空"""

        self.page.open_login_page()

        # 输入空账号和正确密码
        self.page.input_username("")
        self.page.input_password(PASSWORD)

        # 点击登录
        self.page.click_login()

        # 断言账号不能为空
        error = self.page.get_username_error()

        assert error == "账号不能为空", \
            f"账号为空提示错误，实际提示：{error}"

        # 断言仍在登录页面
        assert self.page.is_still_login_page(), \
            "账号为空，系统却离开了登录页面"

        print("账号为空测试通过")

    def test_02_password_empty(self):
        """测试密码为空"""

        self.page.open_login_page()

        # 输入正确账号和空密码
        self.page.input_username(USERNAME)
        self.page.input_password("")

        # 点击登录
        self.page.click_login()

        # 断言密码不能为空
        error = self.page.get_password_error()

        assert error == "密码不能为空", \
            f"密码为空提示错误，实际提示：{error}"

        # 断言仍在登录页面
        assert self.page.is_still_login_page(), \
            "密码为空，系统却离开了登录页面"

        print("密码为空测试通过")

    def test_03_username_error(self):
        """测试账号错误"""

        self.page.open_login_page()

        # 输入错误账号和正确密码
        self.page.login("wrong_username_123", PASSWORD)

        # 如果出现滑块，需要人工拖动
        # PageLogin.login() 已经处理滑块等待

        # 自动获取登录失败提示
        error = self.page.get_login_error()

        # 断言错误提示
        assert "密码不正确" in error, \
            f"账号错误提示不正确，实际提示：{error}"

        # 断言没有登录成功
        assert self.page.is_still_login_page(), \
            "账号错误，系统却进入了后台首页"

        print("账号错误测试通过，提示：", error)

    def test_04_password_error(self):
        """测试密码错误"""

        self.page.open_login_page()

        # 输入正确账号和错误密码
        self.page.login(USERNAME, "wrong_password_123")

        # 如果出现滑块，需要人工拖动
        # PageLogin.login() 已经处理滑块等待

        # 自动获取登录失败提示
        error = self.page.get_login_error()

        # 断言错误提示
        assert "密码不正确" in error, \
            f"密码错误提示不正确，实际提示：{error}"

        # 断言没有登录成功
        assert self.page.is_still_login_page(), \
            "密码错误，系统却进入了后台首页"

        print("密码错误测试通过，提示：", error)


if __name__ == "__main__":
    pytest.main(["-v", "-s", "test_login_fail.py"])
