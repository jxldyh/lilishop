#导包
import time

from selenium import webdriver
#创建浏览器对象
driver = webdriver.Chrome()
#访问网页
driver.get("https://www.baidu.com")
#等待3秒
time.sleep(3)
#退出浏览器
driver.quit()
