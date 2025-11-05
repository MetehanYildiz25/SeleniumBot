from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time
import random

USERNAME = "turkiyepowerlifting"
PASSWORD = "*Mete2525"
TARGET_USER = "sakaryauni"

def random_wait(min_s=2, max_s=5):
    time.sleep(random.uniform(min_s, max_s))

options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")
options.add_argument("--disable-blink-features=AutomationControlled")

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

try:
    driver.get("https://www.instagram.com/")
    random_wait()

    WebDriverWait(driver, 15).until(EC.presence_of_element_located((By.NAME, "username"))).send_keys(USERNAME)
    driver.find_element(By.NAME, "password").send_keys(PASSWORD)
    driver.find_element(By.XPATH, "//button[@type='submit']").click()
    random_wait(5, 7)

    try:
        not_now = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Not Now')]"))
        )
        not_now.click()
    except:
        pass

    driver.get(f"https://www.instagram.com/{TARGET_USER}/")
    random_wait(4, 6)

    followers_button = WebDriverWait(driver, 15).until(
        EC.element_to_be_clickable((By.XPATH, "//a[contains(@href,'/followers')]"))
    )
    followers_button.click()
    print("✅ Takipçiler sayfasına gidiliyor...")

    scroll_box = WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.XPATH, "//div[@role='dialog']//div[contains(@style,'overflow')]"))
    )
    print("✅ Takipçi listesi yüklendi.")

    for _ in range(10):
        driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight", scroll_box)
        time.sleep(2)

    buttons = scroll_box.find_elements(By.TAG_NAME, "button")
    follow_buttons = [btn for btn in buttons if btn.text.lower() in ["follow", "takip et"]]

    print(f"🔎 Takip edilebilecek kişi sayısı: {len(follow_buttons)}")

    follow_count = 0
    for index, btn in enumerate(follow_buttons[:20]):
        try:
            driver.execute_script("arguments[0].click();", btn)
            follow_count += 1
            print(f"✅ {index+1}. kullanıcı takip edildi.")
            random_wait(2, 4)
        except Exception as e:
            print(f"⚠️ {index+1}. kullanıcıda hata: {e}")
            continue

    print(f"\n🎉 Toplam {follow_count} kişi başarıyla takip edildi.")

except Exception as ex:
    print(f"❌ Genel hata oluştu: {ex}")

finally:
    input("Tarayıcıyı kapatmak için ENTER'a bas...")
    driver.quit()
