import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select


class Tools:
    """浏览器驱动类"""

    #类属性
    driver = None

    @classmethod
    def get_driver(cls):
        """获取浏览器驱动"""

        if cls.driver is None:
            path = "D:\\csSoftware\\Python311\\chromedriver.exe"
            ser = Service(executable_path=path)
            cls.driver = webdriver.Chrome(service=ser)
            cls.driver.maximize_window()
            cls.driver.implicitly_wait(10)

        return cls.driver

    @classmethod
    def quit_driver(cls):
        """退出浏览器驱动"""
        if cls.driver:
            time.sleep(2)
            cls.driver.quit()
            cls.driver = None # 置空
            
if __name__ == '__main__':
    driver = Tools.get_driver()
    driver.get("http://www.baidu.com")