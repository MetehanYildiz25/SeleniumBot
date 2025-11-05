from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

options = webdriver.ChromeOptions()
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_argument("start-maximized")
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option('useAutomationExtension', False)

driver = webdriver.Chrome(options=options)


url="https://www.google.com/"

driver.get(url)

time.sleep(2)


Searchinput=driver.find_element(By.NAME,"q")

time.sleep(2)
Searchinput.send_keys("github")
time.sleep(2)
Searchinput.send_keys(Keys.ENTER)
time.sleep(2)

a=driver.find_element(By.XPATH,'//*[@id="rso"]/div[1]/div/div/div/div/div/div/div/div[1]/div[2]/div/div/span/a/h3')


time.sleep(2)

a.click()


time.sleep(2)
driver.close()


