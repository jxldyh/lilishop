"""所有页面对象的公共基类。"""
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

from config import TIMEOUT


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, TIMEOUT)

    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def input_text(self, locator, value, clear=True):
        element = self.find(locator)
        if clear:
            element.clear()
        if value is not None:
            element.send_keys(value)
        return element

    def is_visible(self, locator, timeout=3):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def get_text(self, locator):
        return self.find(locator).text

    def wait_url_contains(self, text, timeout=None):
        wait = WebDriverWait(self.driver, timeout or TIMEOUT)
        return wait.until(lambda d: text in d.current_url)
