import time
from selenium测试 import webdriver
from selenium测试.webdriver.chrome.service import Service
path = "D:\\csSoftware\\Python311\\chromedriver.exe"
ser = Service(executable_path=path)
driver = webdriver.Chrome(service=ser)
driver.get("https://admin-b2b2c.pickmall.cn ")
time.sleep(10)
driver.quit()