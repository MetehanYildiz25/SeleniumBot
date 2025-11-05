# instagram_bot.py

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time
import random

def random_wait(min_s=2, max_s=4):
    time.sleep(random.uniform(min_s, max_s))

def start_bot(username, password, target_user, max_follow, proxy=None):
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    if proxy:
        options.add_argument(f'--proxy-server={proxy}')

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

    try:
        driver.get("https://www.instagram.com/")
        random_wait()

        WebDriverWait(driver, 15).until(EC.presence_of_element_located((By.NAME, "username"))).send_keys(username)
        driver.find_element(By.NAME, "password").send_keys(password)
        driver.find_element(By.XPATH, "//button[@type='submit']").click()
        random_wait(5, 7)

        for _ in range(2):
            try:
                not_now = WebDriverWait(driver, 10).until(
                    EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Not Now') or contains(text(),'Şimdi Değil')]"))
                )
                not_now.click()
                random_wait()
            except:
                pass

        driver.get(f"https://www.instagram.com/{target_user}/")
        random_wait()

        followers_button = WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable((By.XPATH, "//a[contains(@href,'/followers')]"))
        )
        driver.execute_script("arguments[0].click();", followers_button)

        scroll_box = WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.XPATH, "//div[@role='dialog']//div[contains(@style,'overflow')]"))
        )

        for _ in range(10):
            driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight", scroll_box)
            time.sleep(2)

        buttons = scroll_box.find_elements(By.TAG_NAME, "button")
        follow_count = 0

        for i, button in enumerate(buttons):
            try:
                if follow_count >= int(max_follow):
                    break

                btn_text = button.text.strip().lower()
                if btn_text in ["takip et", "follow"]:
                    driver.execute_script("arguments[0].click();", button)
                    follow_count += 1
                    print(f"{i+1}. kişi takip edildi.")
                    random_wait(2, 3)
                else:
                    print(f"{i+1}. kişi zaten takipte: {btn_text}")
            except Exception as e:
                print(f"{i+1}. kişi atlandı. Hata: {e}")
                continue

        print(f"{username} hesabıyla toplam {follow_count} kişi takip edildi.")
    except Exception as ex:
        print(f"{username} hesabında hata: {ex}")
    finally:
        driver.quit()
