
import pytest

from config import USERNAME, PASSWORD
from tools import Tools
from lx.page_login import PageLogin


class TestLogin:
    """登录成功测试类"""

    def setup_method(self):
        """前置操作：启动浏览器"""
        self.driver = Tools.get_driver()
        self.page = PageLogin(self.driver)

    def teardown_method(self):
        """后置操作：关闭浏览器"""
        Tools.quit_driver()

    def test_01_login_success(self):
        """测试正确账号密码登录成功及退出登录"""

        # 1. 打开登录页面
        self.page.open_login_page()

        # 2. 输入正确账号密码并点击登录
        self.page.login(USERNAME, PASSWORD)

        # 3. 断言登录成功
        assert self.page.is_login_success(), \
            "登录失败，未进入后台首页"

        print("登录成功，已进入后台首页")

        # 4. 执行退出登录
        self.page.logout()

        # 5. 断言退出成功
        assert self.page.is_logout_success(), \
            "退出登录失败，未返回登录页面"

        print("退出登录成功，已返回登录页面")


if __name__ == "__main__":
    pytest.main(["-v", "-s", "test_login.py"])
