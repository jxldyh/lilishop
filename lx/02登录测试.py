import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
path = "D:\\csSoftware\\Python311\\chromedriver.exe"
ser = Service(executable_path=path)
driver = webdriver.Chrome(service=ser)
driver.get("https://hmshop-test.itheima.net/Home/user/login.html")

# 页面操作
# 输入操作

# 点击操作
time.sleep(100000)
driver.quit()