
"""后台首页对象：封装首页判断及头像菜单退出登录。"""
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

from base_page import BasePage
from page.page_login import PageLogin


class PageHome(BasePage):

    # 右上角头像按钮
    USER_MENU = (
        By.CSS_SELECTOR,
        "button.dropList[role='button']"
    )

    # 退出登录菜单
    LOGOUT_ITEM = (
        By.XPATH,
        "//li[contains(@class, 'el-dropdown-menu__item') "
        "and contains(normalize-space(.), '退出登录')]"
    )

    def is_home_page(self):
        return "/home" in self.driver.current_url

    def logout(self):
        """点击头像，展开菜单，退出登录。"""

        # 1. 找到右上角用户头像
        avatar = self.wait.until(
            EC.element_to_be_clickable(self.USER_MENU)
        )

        # 2. 如果菜单没有展开，则点击头像
        if avatar.get_attribute("aria-expanded") != "true":
            avatar.click()

        # 3. 等待菜单展开
        try:
            self.wait.until(
                lambda driver:
                driver.find_element(*self.USER_MENU)
                .get_attribute("aria-expanded") == "true"
            )
        except TimeoutException:
            raise AssertionError("头像下拉菜单没有成功展开")

        # 4. 等待退出登录选项
        try:
            logout_item = self.wait.until(
                EC.element_to_be_clickable(self.LOGOUT_ITEM)
            )
        except TimeoutException:
            menu_texts = [
                item.text.strip()
                for item in self.driver.find_elements(
                    By.CSS_SELECTOR,
                    "li.el-dropdown-menu__item"
                )
                if item.is_displayed()
            ]

            raise AssertionError(
                f"未找到退出登录按钮，当前菜单内容：{menu_texts}"
            )

        # 5. 点击退出登录
        logout_item.click()

        # 6. 等待返回登录页面
        self.wait.until(
            lambda driver: "/login" in driver.current_url
        )

        # 7. 确认用户名输入框重新出现
        self.wait.until(
            EC.visibility_of_element_located(
                PageLogin(self.driver).username
            )
        )

        print("退出登录成功，已返回登录页面")