
from config import USERNAME, PASSWORD
from tools import Tools
from lx.page_login import PageLogin


class TestLoginFail:
    """登录失败测试类"""

    def setup_method(self):
        """初始化浏览器"""
        self.driver = Tools.get_driver()
        self.page = PageLogin(self.driver)

    def teardown_method(self):
        """关闭浏览器"""
        Tools.quit_driver()

    def test_01_username_error(self):
        """测试账号错误"""

        # 1. 打开登录页面
        self.page.open_login_page()

        # 2. 输入错误账号和正确密码
        self.page.login("错误账号123456", PASSWORD)

        # 3. 等待并获取登录失败提示
        error = self.page.get_login_error()

        # 4. 断言提示密码不正确
        assert "密码不正确" in error, \
            f"账号错误提示不符合预期，实际提示：{error}"

        print(f"\n账号错误测试通过：{error}")

    def test_02_password_error(self):
        """测试密码错误"""

        # 1. 打开登录页面
        self.page.open_login_page()

        # 2. 输入正确账号和错误密码
        self.page.login(USERNAME, "错误密码123456")

        # 3. 获取登录失败提示
        error = self.page.get_login_error()

        # 4. 断言密码错误提示
        assert "密码不正确" in error, \
            f"密码错误提示不符合预期，实际提示：{error}"

        print(f"\n密码错误测试通过：{error}")

    def test_03_username_empty(self):
        """测试账号为空"""

        # 1. 打开登录页面
        self.page.open_login_page()

        # 2. 账号留空，输入密码
        self.page.login("", PASSWORD)

        # 3. 获取表单错误信息
        errors = self.page.get_form_errors()

        # 4. 断言账号不能为空
        assert "账号不能为空" in errors, \
            f"未显示账号不能为空，实际提示：{errors}"

        print("\n账号为空测试通过")

    def test_04_password_empty(self):
        """测试密码为空"""

        # 1. 打开登录页面
        self.page.open_login_page()

        # 2. 输入账号，密码留空
        self.page.login(USERNAME, "")

        # 3. 获取表单错误信息
        errors = self.page.get_form_errors()

        # 4. 断言密码不能为空
        assert "密码不能为空" in errors, \
            f"未显示密码不能为空，实际提示：{errors}"

        print("\n密码为空测试通过")
