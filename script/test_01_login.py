
from config import USERNAME, PASSWORD
from tools import Tools
from lx.page_login import PageLogin


class TestLogin:
    """登录测试类"""

    def setup_method(self):
        self.driver = Tools.get_driver()
        self.page = PageLogin(self.driver)

    def teardown_method(self):
        Tools.quit_driver()

    def test_01_login_success(self):
        """测试管理员登录成功"""

        # 打开登录页面
        self.page.open_login_page()

        # 获取登录前网址
        old_url = self.driver.current_url

        # 执行登录（遇到验证码时人工处理）
        self.page.login(USERNAME, PASSWORD)

        # 断言登录成功
        assert self.page.is_login_success(old_url), "登录失败"
