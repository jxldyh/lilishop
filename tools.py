"""Chrome 浏览器驱动管理。"""
from selenium import webdriver


class Tools:
    driver = None

    @classmethod
    def get_driver(cls):
        if cls.driver is None:
            options = webdriver.ChromeOptions()
            options.add_argument("--start-maximized")
            options.add_argument("--disable-notifications")
            # Selenium Manager 自动匹配当前 Chrome 版本的 ChromeDriver
            cls.driver = webdriver.Chrome(options=options)
            cls.driver.implicitly_wait(2)
        return cls.driver

    @classmethod
    def quit_driver(cls):
        if cls.driver is not None:
            cls.driver.quit()
            cls.driver = None
