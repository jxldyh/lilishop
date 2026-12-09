"""登录成功及退出登录测试。"""
from config import USERNAME, PASSWORD
from tools import Tools
from page.page_login import PageLogin
from page.page_home import PageHome


class TestLogin:
    def setup_method(self):
        self.driver = Tools.get_driver()
        self.login_page = PageLogin(self.driver)

    def teardown_method(self):
        Tools.quit_driver()

    def test_01_login_success_and_logout(self):
        """正确登录后进入首页，再从右上角头像菜单退出登录。"""
        assert USERNAME and PASSWORD, (
            "请先在环境变量 LILISHOP_USERNAME / LILISHOP_PASSWORD 中配置测试账号密码"
        )

        self.login_page.open_login_page()
        self.login_page.login(USERNAME, PASSWORD)

        assert self.login_page.is_login_success(), "登录失败，未进入后台首页"

        home_page = PageHome(self.driver)
        assert home_page.is_home_page(), "当前页面不是后台首页"

        home_page.logout()
        assert self.login_page.is_logout_success(), "退出登录失败，未返回登录页面"
