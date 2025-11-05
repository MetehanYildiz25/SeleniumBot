import undetected_chromedriver as uc
from githubUserInfo import sifre,Kullanici_adi
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
import time
import random

class instagram:
    def __init__(self,sifre,kullanici_adi):

        options = uc.ChromeOptions()
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_argument("--disable-infobars")
        options.add_argument("--start-maximized")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")

        # Tarayıcı başlat
    
        self.browser=uc.Chrome(options=options)
        self.kullanici_adi=kullanici_adi
        self.sifre=sifre
        
    def instagramgiris(self):
        self.browser.get("https://www.instagram.com/")
        time.sleep(3)

        self.browser.find_element(By.XPATH,"//*[@id='loginForm']/div[1]/div[1]/div/label/input").send_keys(self.kullanici_adi)


        time.sleep(3)

        a=self.browser.find_element(By.XPATH,"//*[@id='loginForm']/div[1]/div[2]/div/label/input")
        a.send_keys(self.sifre)

        time.sleep(3)

        a.send_keys(Keys.ENTER)
        

        #self.browser.find_element(By.XPATH,"/html/body/div[1]/div/div/div[2]/div/div/div[1]/div[1]/div/section/main/article/div[2]/div[1]/div[2]/div/form/div[1]/div[3]").click()

        time.sleep(5)

    def random_bekle(self, min_saniye=2, max_saniye=5):
        time.sleep(random.uniform(min_saniye, max_saniye))

    def getinstagramtakip(self):
        self.browser.get(f"https://www.instagram.com/{self.kullanici_adi}")
        time.sleep(3)
        wait = WebDriverWait(self.browser, 15)
        takipcilistesi = wait.until(EC.element_to_be_clickable(
    (By.XPATH, "//header//ul/li[2]//a")
))
        takipcilistesi.click()
        time.sleep(3)
    
    def takiplistesi(self):

        self.browser.get(f"https://www.instagram.com/{self.kullanici_adi}")
        time.sleep(3)

        self.browser.find_element(By.XPATH, '//a[contains(@href,"/followers")]').click()
        time.sleep(3)
        dialog=self.browser.find_element(By.CSS_SELECTOR, 'div[role="dialog"] div[style*="overflow: hidden"]')
        followerCount =len(dialog.find_elements(By.XPATH, './/div[contains(@class, "x1dm5mii")]'))

        print(f"ilk sayı:{followerCount}")

        followers=dialog.find_elements(By.XPATH, './/div[contains(@class, "x1dm5mii")]')

        for user in followers:
            link=user.find_element(By.XPATH, './/a').get_attribute('href')
            self.random_bekle(2,5)

            print(link)

try:
    insta=instagram(sifre,Kullanici_adi)
    insta.instagramgiris()
    insta.getinstagramtakip()
    insta.takiplistesi()
except Exception as e:
    print("Hata oluştu:", e)
finally:
    input("Tarayıcıyı kapatmak için Enter'a bas...")