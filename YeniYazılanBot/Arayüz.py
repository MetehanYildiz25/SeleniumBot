import tkinter as tk
from tkinter import messagebox

def submit():
    username = entry_username.get()
    password = entry_password.get()
    target_user = entry_target_user.get()
    max_follow = entry_max_follow.get()
    proxy = entry_proxy.get()

    if not (username and password and target_user and max_follow):
        messagebox.showwarning("Eksik Bilgi", "Lütfen tüm alanları doldurunuz.")
        return

    # Burada bilgileri konsola yazdırabiliriz (test için)
    print(f"Kullanıcı Adı: {username}")
    print(f"Şifre: {'*' * len(password)}")
    print(f"Hedef Kullanıcı: {target_user}")
    print(f"Maksimum Takip: {max_follow}")
    print(f"Proxy: {proxy}")

    # Daha sonra buraya bot fonksiyonunu bağlayacağız

# Arayüz penceresi oluştur
root = tk.Tk()
root.title("Instagram Takip Botu")
root.geometry("400x300")

# Etiketler ve Giriş Kutuları
tk.Label(root, text="Instagram Kullanıcı Adı:").pack()
entry_username = tk.Entry(root, width=40)
entry_username.pack()

tk.Label(root, text="Şifre:").pack()
entry_password = tk.Entry(root, show='*', width=40)
entry_password.pack()

tk.Label(root, text="Hedef Kullanıcı:").pack()
entry_target_user = tk.Entry(root, width=40)
entry_target_user.pack()

tk.Label(root, text="Takip Edilecek Kişi Sayısı:").pack()
entry_max_follow = tk.Entry(root, width=40)
entry_max_follow.pack()

tk.Label(root, text="Proxy (opsiyonel):").pack()
entry_proxy = tk.Entry(root, width=40)
entry_proxy.pack()

# Gönder Butonu
tk.Button(root, text="Başlat", command=submit).pack(pady=10)

# Pencereyi göster
root.mainloop()