from selenium import webdriver
import time

driver=webdriver.Chrome()

url='https://www.github.com/'

driver.get(url)

time.sleep(2)

print(driver.title)

#driver.save_screenshot("ekran_görüntüsü.png")

time.sleep(2)
url='https://www.google.com/'
driver.get(url)

if "Google" in driver.title:
    print("google title ı var")
    driver.save_screenshot("ekran_görüntüsü1.png")
    
time.sleep(2)

driver.back()
time.sleep(2)
driver.close()

