"""登录失败测试：账号错误、密码错误、账号为空、密码为空。"""
from config import USERNAME, PASSWORD
from tools import Tools
from page.page_login import PageLogin


class TestLoginFail:
    def setup_method(self):
        self.driver = Tools.get_driver()
        self.page = PageLogin(self.driver)

    def teardown_method(self):
        Tools.quit_driver()

    def test_01_username_error(self):
        """账号错误：根据当前页面实际表现，统一提示密码不正确。"""
        self.page.open_login_page()
        self.page.login("错误账号123456", PASSWORD or "测试密码")
        error = self.page.get_login_error()
        assert "密码不正确" in error, f"账号错误提示不符合预期，实际提示：{error}"

    def test_02_password_error(self):
        """密码错误。"""
        assert USERNAME, "请配置 LILISHOP_USERNAME 后再执行密码错误用例"
        self.page.open_login_page()
        self.page.login(USERNAME, "错误密码123456")
        error = self.page.get_login_error()
        assert "密码不正确" in error, f"密码错误提示不符合预期，实际提示：{error}"

    def test_03_username_empty(self):
        """账号为空。"""
        self.page.open_login_page()
        self.page.login("", PASSWORD or "测试密码")
        errors = self.page.get_form_errors()
        assert "账号不能为空" in errors, f"未显示账号不能为空，实际提示：{errors}"

    def test_04_password_empty(self):
        """密码为空。"""
        assert USERNAME, "请配置 LILISHOP_USERNAME 后再执行密码为空用例"
        self.page.open_login_page()
        self.page.login(USERNAME, "")
        errors = self.page.get_form_errors()
        assert "密码不能为空" in errors, f"未显示密码不能为空，实际提示：{errors}"
