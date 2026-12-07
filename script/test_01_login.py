"""平台管理端登录成功测试。"""
from config import USERNAME, PASSWORD
from lx.page_login import PageLogin
from tools import Tools


class TestLogin:
    def setup_method(self):
        self.driver = Tools.get_driver()
        self.page = PageLogin(self.driver)

    def teardown_method(self):
        Tools.quit_driver()

    def test_01_login_success(self):
        self.page.open()
        self.page.login(USERNAME, PASSWORD)
        assert self.page.wait_login_success(), "登录失败：登录表单仍然显示，请检查账号密码或页面定位器。"
