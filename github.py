from githubUserInfo import sifre,Kullanici_adi


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

import time

class Github:
    def __init__(self, Kullanici_adi,sifre):
        self.browser=webdriver.Chrome()
        self.Kullanici_adi=Kullanici_adi
        self.sifre=sifre

    def githubgiris(self):
        self.browser.get("https://github.com/login")
        time.sleep(2)

        self.browser.find_element(By.XPATH,"//*[@id='login_field']").send_keys(self.Kullanici_adi)
        time.sleep(2)
        self.browser.find_element(By.XPATH,"//*[@id='password']").send_keys(self.sifre)

        time.sleep(2)
        self.browser.find_element(By.XPATH,"//*[@id='login']/div[4]/form/div/input[13]").click()
        

github=Github(Kullanici_adi,sifre)
github.githubgiris()

time.sleep(10)

        

