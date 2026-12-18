
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import numpy as np

from src.core.islemler import *


class FotoFiltreUygulamasi:

    def __init__(self, root):
        self.root = root
        self.root.title("Mini Foto Filtre")
        self.root.geometry("1100x750")
        self.root.configure(bg="#20242c")

        self.orijinal = None
        self.sonuc = None
        self.foto_tk = None

        self.arayuz_olustur()

    def arayuz_olustur(self):

        baslik = tk.Label(
            self.root,
            text="MİNİ FOTO FİLTRE",
            font=("Arial", 22, "bold"),
            bg="#20242c",
            fg="white"
        )
        baslik.pack(pady=15)

        self.foto_alani = tk.Label(
            self.root,
            text="Fotoğraf seçerek başlayın",
            bg="#303641",
            fg="white",
            width=80,
            height=22
        )
        self.foto_alani.pack(pady=10)

        butonlar = tk.Frame(self.root, bg="#20242c")
        butonlar.pack(pady=10)

        tk.Button(butonlar, text="Fotoğraf Aç",
                  command=self.fotograf_ac).grid(row=0, column=0, padx=5, pady=5)

        tk.Button(butonlar, text="Gri",
                  command=lambda: self.filtre_uygula(gri)).grid(row=0, column=1, padx=5)

        tk.Button(butonlar, text="Negatif",
                  command=lambda: self.filtre_uygula(negatif)).grid(row=0, column=2, padx=5)

        tk.Button(butonlar, text="Sepya",
                  command=lambda: self.filtre_uygula(sepya)).grid(row=0, column=3, padx=5)

        tk.Button(butonlar, text="Eşikleme",
                  command=lambda: self.filtre_uygula(esik)).grid(row=0, column=4, padx=5)

        tk.Button(butonlar, text="Döndür",
                  command=lambda: self.filtre_uygula(dondur)).grid(row=0, column=5, padx=5)

        tk.Button(butonlar, text="Aynala",
                  command=lambda: self.filtre_uygula(aynala)).grid(row=1, column=0, padx=5, pady=5)

        tk.Button(butonlar, text="Bulanıklaştır",
                  command=lambda: self.filtre_uygula(bulanik)).grid(row=1, column=1, padx=5)

        tk.Button(butonlar, text="Kenar Bul",
                  command=lambda: self.filtre_uygula(kenar)).grid(row=1, column=2, padx=5)

        tk.Button(butonlar, text="Keskinleştir",
                  command=lambda: self.filtre_uygula(keskinlestir)).grid(row=1, column=3, padx=5)

        tk.Button(butonlar, text="Damga",
                  command=self.damga_uygula).grid(row=1, column=4, padx=5)

        tk.Button(butonlar, text="Kaydet",
                  command=self.fotograf_kaydet).grid(row=1, column=5, padx=5)

        tk.Button(butonlar, text="Orijinale Dön",
                  command=self.orijinale_don).grid(row=2, column=0, padx=5, pady=5)

        self.parlaklik_ayari = tk.Scale(
            self.root,
            from_=-100,
            to=100,
            orient=tk.HORIZONTAL,
            label="Parlaklık",
            command=self.parlaklik_degistir,
            bg="#20242c",
            fg="white",
            highlightthickness=0,
            length=350
        )
        self.parlaklik_ayari.pack(pady=10)

    def fotograf_ac(self):

        yol = filedialog.askopenfilename(
            filetypes=[("Resim Dosyaları", "*.png *.jpg *.jpeg")]
        )

        if not yol:
            return

        try:
            self.orijinal = yukle(yol)
            self.sonuc = self.orijinal.copy()
            self.parlaklik_ayari.set(0)
            self.goster(self.sonuc)

        except Exception as hata:
            messagebox.showerror("Hata", str(hata))

    def goster(self, d):

        im = Image.fromarray(d.astype(np.uint8))
        im.thumbnail((1000, 600), Image.Resampling.LANCZOS)

        self.foto_tk = ImageTk.PhotoImage(im)
        self.foto_alani.config(image=self.foto_tk, text="")

    def filtre_uygula(self, fonksiyon):

        if self.orijinal is None:
            messagebox.showwarning("Uyarı", "Önce fotoğraf seçmelisiniz.")
            return

        try:
            self.sonuc = fonksiyon(self.sonuc)
            self.goster(self.sonuc)

        except Exception as hata:
            messagebox.showerror("Hata", str(hata))

    def parlaklik_degistir(self, miktar):

        if self.orijinal is None:
            return

        miktar = int(float(miktar))
        self.sonuc = parlaklik(self.orijinal, miktar)
        self.goster(self.sonuc)

    def damga_uygula(self):

        if self.orijinal is None:
            messagebox.showwarning("Uyarı", "Önce fotoğraf seçmelisiniz.")
            return

        self.sonuc = damga(self.sonuc)
        self.goster(self.sonuc)

    def fotograf_kaydet(self):

        if self.sonuc is None:
            messagebox.showwarning("Uyarı", "Kaydedilecek fotoğraf yok.")
            return

        yol = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG", "*.png"), ("JPEG", "*.jpg")]
        )

        if yol:
            try:
                kaydet(self.sonuc, yol)
                messagebox.showinfo("Başarılı", "Fotoğraf kaydedildi!")

            except Exception as hata:
                messagebox.showerror("Hata", str(hata))

    def orijinale_don(self):

        if self.orijinal is None:
            return

        self.sonuc = self.orijinal.copy()
        self.parlaklik_ayari.set(0)
        self.goster(self.sonuc)
