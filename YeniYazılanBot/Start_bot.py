import tkinter as tk
from tkinter import messagebox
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

def start_bot(username, password, target_user, max_follow, proxy):
    options = webdriver.ChromeOptions()
    #options.add_argument("--headless=new")  # Tarayıcıyı arka planda çalıştırmak için
    options.add_argument("--start-maximized")
    options.add_argument("--disable-blink-features=AutomationControlled")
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

                # Takipçi listesi alanını bul
        scroll_box = WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.XPATH, "//div[@role='dialog']//div[contains(@style,'overflow')]"))
        )

        # Scroll
        for _ in range(10):
            driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight", scroll_box)
            time.sleep(2)

        # Tüm butonları al
        buttons = scroll_box.find_elements(By.TAG_NAME, "button")
        follow_count = 0

        for i, button in enumerate(buttons):
            try:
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


        messagebox.showinfo("İşlem Tamamlandı", f"{follow_count} kullanıcı başarıyla takip edildi.")
    except Exception as ex:
        messagebox.showerror("Hata", str(ex))
    finally:
        driver.quit()

def start_bot_from_gui():
    username = entry_username.get()
    password = entry_password.get()
    target = entry_target.get()
    max_follow = entry_max_follow.get()
    proxy = entry_proxy.get()

    if not username or not password or not target or not max_follow:
        messagebox.showerror("Hata", "Lütfen tüm alanları doldurun.")
        return

    try:
        start_bot(username, password, target, max_follow, proxy)
    except Exception as e:
        messagebox.showerror("Çalıştırma Hatası", str(e))

# GUI Arayüz
root = tk.Tk()
root.title("Instagram Takip Botu")
root.geometry("400x330")
root.resizable(False, False)

tk.Label(root, text="Kullanıcı Adı").pack()
entry_username = tk.Entry(root, width=30)
entry_username.pack()

tk.Label(root, text="Şifre").pack()
entry_password = tk.Entry(root, show="*", width=30)
entry_password.pack()

tk.Label(root, text="Hedef Kullanıcı (örnek: sakaryauni)").pack()
entry_target = tk.Entry(root, width=30)
entry_target.pack()

tk.Label(root, text="Kaç kişi takip edilsin?").pack()
entry_max_follow = tk.Entry(root, width=30)
entry_max_follow.insert(0, "20")
entry_max_follow.pack()

tk.Label(root, text="Proxy (opsiyonel)").pack()
entry_proxy = tk.Entry(root, width=30)
entry_proxy.pack()

tk.Button(root, text="Botu Başlat", command=start_bot_from_gui).pack(pady=10)

root.mainloop()
