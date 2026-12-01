import time


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

path = "D:\\csSoftware\\Python311\\chromedriver.exe"
ser = Service(executable_path=path)
driver = webdriver.Chrome(service=ser)
driver.get("http://192.168.11.128/admin")
driver.implicitly_wait(10) # 隐式等待
driver.maximize_window()


driver.find_element(By.NAME,"username").send_keys("admin")
driver.find_element(By.NAME,"password").send_keys("123456")
driver.find_element(By.ID,"verify_code").send_keys("8888")
driver.find_element(By.NAME,"submit").click()

time.sleep(1)
# WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, "商城"))).click()
# driver.find_element(By.LINK_TEXT,"商城").click()

time.sleep(1)

fr = driver.find_element(By.ID,"workspace")
driver.switch_to.frame(fr)

driver.find_element(By.XPATH,"//*[text()='添加商品']").click()

driver.find_element(By.NAME,"goods_name").send_keys("测试商品test01")

select1 = Select(driver.find_element(By.ID,"cat_id"))
select1.select_by_value("31")

select2 = Select(driver.find_element(By.ID,"cat_id_2"))
select2.select_by_visible_text("运营商")

select3 = Select(driver.find_element(By.ID,"cat_id_3"))  # 选择商品分类
select3.select_by_index(1)

#填写商品价格
driver.find_element(By.NAME,"shop_price").send_keys("99")
driver.find_element(By.NAME,"market_price").send_keys("99")

#是否包邮
driver.find_element(By.ID,"is_free_shipping_label_1").click()

driver.find_element(By.ID,"submit").click()
time.sleep(2)
driver.quit()
