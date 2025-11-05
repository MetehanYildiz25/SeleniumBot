import tkinter as tk
from tkinter import messagebox
import threading
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time, random

def random_wait(min_s=2, max_s=5):
    time.sleep(random.uniform(min_s, max_s))

def run_bot(username, password, target_user):
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")  # HEADLESS MOD
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--window-size=1920,1080")

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

    try:
        driver.get("https://www.instagram.com/")
        random_wait()

        WebDriverWait(driver, 15).until(EC.presence_of_element_located((By.NAME, "username"))).send_keys(username)
        driver.find_element(By.NAME, "password").send_keys(password)
        driver.find_element(By.XPATH, "//button[@type='submit']").click()
        random_wait(5, 7)

        try:
            not_now = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Not Now')]"))
            )
            not_now.click()
        except:
            pass

        driver.get(f"https://www.instagram.com/{target_user}/")
        random_wait(4, 6)

        followers_button = WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable((By.XPATH, "//a[contains(@href,'/followers')]"))
        )
        followers_button.click()

        scroll_box = WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.XPATH, "//div[@role='dialog']//div[contains(@style,'overflow')]"))
        )

        for _ in range(10):
            driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight", scroll_box)
            time.sleep(2)

        buttons = scroll_box.find_elements(By.TAG_NAME, "button")
        follow_buttons = [btn for btn in buttons if btn.text.lower() in ["follow", "takip et"]]

        follow_count = 0
        for index, btn in enumerate(follow_buttons[:20]):
            try:
                driver.execute_script("arguments[0].click();", btn)
                follow_count += 1
                time.sleep(random.uniform(2, 4))
            except:
                continue

        messagebox.showinfo("İşlem Tamam", f"{follow_count} kişi takip edildi.")
    except Exception as ex:
        messagebox.showerror("Hata", str(ex))
    finally:
        driver.quit()


# 🖼️ tkinter GUI
def start_bot():
    username = username_entry.get()
    password = password_entry.get()
    target_user = target_entry.get()

    if not username or not password or not target_user:
        messagebox.showwarning("Eksik Bilgi", "Lütfen tüm alanları doldurun.")
        return

    # Botu ayrı threadde başlat (arayüz donmaz)
    threading.Thread(target=run_bot, args=(username, password, target_user)).start()


root = tk.Tk()
root.title("Instagram Takip Botu")
root.geometry("300x220")

tk.Label(root, text="Kullanıcı Adı").pack()
username_entry = tk.Entry(root)
username_entry.pack()

tk.Label(root, text="Şifre").pack()
password_entry = tk.Entry(root, show="*")
password_entry.pack()

tk.Label(root, text="Hedef Kullanıcı").pack()
target_entry = tk.Entry(root)
target_entry.pack()

tk.Button(root, text="Başlat", command=start_bot).pack(pady=15)

root.mainloop()
