
from config import USERNAME, PASSWORD
from tools import Tools
from lx.page_login import PageLogin


class TestLogin:
    """登录测试类"""

    def setup_method(self):
        self.driver = Tools.get_driver()
        self.page = PageLogin(self.driver)

    def teardown_method(self):
        """关闭浏览器"""
        Tools.quit_driver()

    def test_01_login_success(self):
        """测试登录成功及退出登录"""

        # 1. 打开登录页面
        self.page.open_login_page()

        # 2. 输入账号密码并登录
        self.page.login(USERNAME, PASSWORD)

        # 3. 判断登录成功
        assert self.page.is_login_success(), "登录失败，未进入后台首页"

        print("登录成功，已进入后台首页")

        # 4. 执行退出登录
        self.page.logout()

        # 5. 判断退出是否成功
        assert self.page.is_logout_success(), "退出登录失败"

        print("退出登录成功，已返回登录页面")
