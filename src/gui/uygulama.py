

import tkinter as tk
import numpy as np
from PIL import Image, ImageTk
from src.core import islemler as F
from tkinter import filedialog


class Uygulama:

    def __init__(self):
        self.kok = tk.Tk()
        self.kok.title("Mini Foto Filtre")

        self.dizi = None
        self.taban = None
        self.orijinal = None
        self.tk_resim = None

        self.resim_etiketi = tk.Label(self.kok)
        self.resim_etiketi.pack()

        cerceve = tk.Frame(self.kok)
        cerceve.pack()

        self.kaydirici = tk.Scale(
            cerceve,
            from_=-100,
            to=100,
            orient='horizontal',
            command=self.kaydir
        )
        self.kaydirici.pack()

        self.damga_metni = tk.Entry(self.kok, width=30)
        self.damga_metni.pack()

        tk.Button(
            self.kok,
            text="Damga Ekle",
            command=self.damgala
        ).pack()

        self.durum = tk.Label(self.kok, text="Hazır")
        self.durum.pack()

        self._buton_cubugu([
            ('Fotoğraf Aç', self.ac),
            ('Sıfırla', self.sifirla),
            ('Kaydet', self.kaydet_dosya),
            ('Gri', lambda: self.uygula(F.gri)),
            ('Negatif', lambda: self.uygula(F.negatif)),
            ('Kenar', lambda: self.uygula(F.kenar)),
            ('Keskinleştir', lambda: self.uygula(F.keskinlestir)),
            ('↻ Döndür', lambda: self.uygula(F.dondur)),
            ('⇄ Aynala', lambda: self.uygula(F.aynala)),
        ])

    def goster(self) -> None:
        """Güncel numpy dizisini pencerede göster."""
        im = Image.fromarray(self.dizi.astype(np.uint8))
        self.tk_resim = ImageTk.PhotoImage(im)
        self.resim_etiketi.config(
            image=self.tk_resim,
            width=im.width,
            height=im.height
        )

    def uygula(self, fn) -> None:
        """Seçilen filtreyi GÜNCEL görüntüye uygula (filtreler üst üste birikir)."""
        if self.dizi is None:
            return

        self.dizi = fn(self.dizi)
        self.taban = self.dizi.copy()
        self.kaydirici.set(0)
        self.goster()
        self.durum.config(
            text="Filtre uygulandı. (Sıfırla ile orijinale dönebilirsiniz.)"
        )

    def kaydir(self, deger):
        """Kaydırıcı her oynadığında çalışır: tabana 'deger' kadar parlaklık ekle,
        anında göster. Birikmez — hep taban + güncel kaydırıcı değeri."""
        if self.taban is None:
            return

        self.dizi = F.parlaklik(self.taban, int(deger))
        self.goster()

    def damgala(self):
        """Metin kutusundaki yazıyı görüntüye damga olarak bas."""
        if self.dizi is None:
            return

        metin = self.damga_metni.get().strip() or "© Foto Filtre"
        self.dizi = F.damga(self.dizi, metin)
        self.taban = self.dizi.copy()
        self.kaydirici.set(0)
        self.goster()
        self.durum.config(text=f"Damga eklendi: “{metin}”")

    def _buton_cubugu(self, butonlar):
        cerceve = tk.Frame(self.kok)
        cerceve.pack()

        for metin, komut in butonlar:
            tk.Button(
                cerceve,
                text=metin,
                command=komut
            ).pack(side="left")

    def ac(self):
        yol = filedialog.askopenfilename(
            filetypes=[("Resim Dosyaları", "*.png *.jpg *.jpeg")]
        )

        if not yol:
            return

        self.orijinal = F.yukle(yol)
        self.dizi = self.orijinal.copy()
        self.taban = self.orijinal.copy()

        self.kaydirici.set(0)
        self.goster()
        self.durum.config(text="Fotoğraf açıldı.")

    def sifirla(self):
        if self.orijinal is None:
            return

        self.dizi = self.orijinal.copy()
        self.taban = self.orijinal.copy()

        self.kaydirici.set(0)
        self.goster()
        self.durum.config(text="Orijinal fotoğrafa dönüldü.")

    def kaydet_dosya(self):
        if self.dizi is None:
            return

        yol = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG", "*.png")]
        )

        if not yol:
            return

        F.kaydet(self.dizi, yol)
        self.durum.config(text="Fotoğraf kaydedildi.")


def calistir():
    uygulama = Uygulama()
    uygulama.kok.mainloop()
