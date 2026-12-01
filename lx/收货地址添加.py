import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select

path = "D:\\csSoftware\\Python311\\chromedriver.exe"
ser = Service(executable_path=path)
driver = webdriver.Chrome(service=ser)
driver.get("http://192.168.11.128/Home/user/login.html")
driver.maximize_window()

#登陆成功
ele = driver.find_element(by=By.ID, value="username")
ele.send_keys("13800000001")
driver.find_element(by=By.NAME, value="password").send_keys("123456")
driver.find_element(by=By.ID,value="verify_code").send_keys("8888")

ele1 = (WebDriverWait(driver, 5).
       until(EC.visibility_of_element_located((By.CLASS_NAME, "J-login-submit"))))
ele1.click()

# time.sleep(2)
# driver.find_element(by=By.CLASS_NAME, value="J-login_submit").click()
#进入账户设置
ele2 = WebDriverWait(driver,5).until(EC.visibility_of_element_located((By.XPATH,"//span[text()='账户设置']")))

# 鼠标悬停
action = ActionChains(driver)
action.move_to_element(ele2) # 鼠标悬停
action.perform() #执行鼠标悬停
# 点击收货地址
#添加收货地址 //a[2][text()="收货地址"]
driver.find_element(by=By.XPATH,value='//a[2][text()="收货地址"]').click()

#点击新增收货地址
driver.find_element(by=By.CLASS_NAME, value="co_blue").click()

driver.find_element(by=By.NAME,value="consignee").send_keys("张三")
driver.find_element(by=By.NAME,value="mobile").send_keys("13800000001")
#添加收货地址
select1 = Select(driver.find_element(by=By.ID,value="province"))
select1.select_by_value("1")

select2 = Select(driver.find_element(by=By.ID,value="city"))
select2.select_by_visible_text("市辖区")
select3 = Select(driver.find_element(by=By.ID,value="district"))
select3.select_by_index(1)

#详细地址
driver.find_element(by=By.CSS_SELECTOR,value="[placeholder='详细地址']").send_keys("北京胡同1号")

driver.find_element(by=By.NAME,value="zipcode").send_keys("100000")
time.sleep(1)

driver.find_element(by=By.ID,value="address_submit").click()


time.sleep(2)
driver.quit()