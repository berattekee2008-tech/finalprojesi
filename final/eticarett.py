import datetime
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

INDIRIM_LIMITI = 2500.0
INDIRIM_ORANI = 0.05
KDV_ORANI = 0.10
UCRETSIZ_KARGO_LIMITI = 1500.0
KARGO_UCRETI = 79.90
FATURA_SAYACI = 1000
URUNLER_DOSYASI = os.path.join(BASE_DIR, "urunler.txt")
SIPARISLER_DOSYASI = os.path.join(BASE_DIR, "siparisler.txt")

INDIRIM_KUPONLARI = {
    "LORD5": {"oran": 0.05, "aciklama": "%5 Indirim Kuponu"},
    "LORD10": {"oran": 0.10, "aciklama": "%10 Indirim Kuponu"},
    "LORD15": {"oran": 0.15, "aciklama": "%15 Indirim Kuponu"},
    "LORD20": {"oran": 0.20, "aciklama": "%20 Indirim Kuponu"},
    "LORD25": {"oran": 0.25, "aciklama": "%25 Indirim Kuponu"},
}


def urunleri_oku(dosya_adi=URUNLER_DOSYASI):
    urunler = []
    if not os.path.exists(dosya_adi):
        print(f"Hata: {dosya_adi} dosyasi bulunamadi.")
        return urunler

    with open(dosya_adi, "r", encoding="utf-8") as dosya:
        for satir in dosya:
            satir = satir.strip()
            if satir == "":
                continue

            parcalar = satir.split(",")
            if len(parcalar) < 4:
                print(f"Hata: Hatali satir atlandi -> {satir}")
                continue

            kod = parcalar[0].strip()
            ad = parcalar[1].strip()
            fiyat = float(parcalar[2].strip())
            stok = int(parcalar[3].strip())

            if kod == "0":
                kategori = "T-Shirt"
            elif kod == "1":
                kategori = "Sweatshirt"
            elif kod == "2":
                kategori = "Ceket"
            else:
                print(f"Hata: '{ad}' icin gecersiz kategori kodu ('{kod}')! Urun atlaniyor.")
                continue

            urunler.append({
                "kod": kod,
                "ad": ad,
                "fiyat": fiyat,
                "stok": stok,
                "kategori": kategori,
            })

    return urunler


def stoklari_dosyaya_kaydet(urunler, dosya_adi=URUNLER_DOSYASI):
    with open(dosya_adi, "w", encoding="utf-8") as dosya:
        for urun in urunler:
            dosya.write(f"{urun['kod']},{urun['ad']},{urun['fiyat']:.2f},{urun['stok']}\n")
        dosya.flush()
        os.fsync(dosya.fileno())