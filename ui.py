import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service

path = "D:\\csSoftware\\Python311\\chromedriver.exe"
ser = Service(executable_path=path)
driver = webdriver.Chrome(service=ser)
driver.get("http://192.168.11.128/admin")

time.sleep(2)
driver.quit()