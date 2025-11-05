# gui.py

import tkinter as tk
from tkinter import messagebox
from instagram_bot import *

hesap_listesi = []

def hesap_ekle():
    username = entry_username.get().strip()
    password = entry_password.get().strip()
    target = entry_target.get().strip()
    max_follow = entry_max_follow.get().strip()
    proxy = entry_proxy.get().strip() or None

    if not (username and password and target and max_follow):
        messagebox.showerror("Eksik Bilgi", "Kullanıcı adı, şifre, hedef kullanıcı ve takip sayısı zorunludur!")
        return

    hesap = {
        "username": username,
        "password": password,
        "target": target,
        "max_follow": max_follow,
        "proxy": proxy
    }

    hesap_listesi.append(hesap)
    messagebox.showinfo("Hesap Eklendi", f"{username} hesabı eklendi.")

def tum_hesaplarla_baslat():
    if not hesap_listesi:
        messagebox.showwarning("Hesap Yok", "Lütfen önce hesap ekleyin.")
        return

    for hesap in hesap_listesi:
        try:
            start_bot(
                hesap["username"],
                hesap["password"],
                hesap["target"],
                hesap["max_follow"],
                hesap["proxy"]
            )
        except Exception as e:
            print(f"{hesap['username']} için hata: {e}")

def hesaplari_goster():
    if not hesap_listesi:
        messagebox.showinfo("Hesaplar", "Henüz hesap eklenmedi.")
    else:
        mesaj = "\n".join([f"{i+1}. {h['username']} → {h['target']}" for i, h in enumerate(hesap_listesi)])
        messagebox.showinfo("Eklenen Hesaplar", mesaj)

# GUI Arayüz
root = tk.Tk()
root.title("Instagram Takip Botu (Çoklu Hesap)")
root.geometry("400x420")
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

tk.Button(root, text="Hesap Ekle", command=hesap_ekle).pack(pady=5)
tk.Button(root, text="Eklenen Hesapları Gör", command=hesaplari_goster).pack(pady=5)
tk.Button(root, text="Tüm Hesaplarla Başlat", command=tum_hesaplarla_baslat).pack(pady=10)

root.mainloop()
