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
    #birinci kısım bitti


def stoklari_dosyaya_kaydet(urunler, dosya_adi=URUNLER_DOSYASI):
    with open(dosya_adi, "w", encoding="utf-8") as dosya:
        for urun in urunler:
            dosya.write(f"{urun['kod']},{urun['ad']},{urun['fiyat']:.2f},{urun['stok']}\n")
        dosya.flush()
        os.fsync(dosya.fileno())

        def kategori_urunlerini_listele(urunler, kategori_adi):
    secili_urunler = [u for u in urunler if u["kategori"] == kategori_adi]
    if not secili_urunler:
        print(f"'{kategori_adi}' kategorisinde urun bulunamadi.")
        return []

    print(f"\n--- {kategori_adi.upper()} URUNLERI ---")
    for idx, urun in enumerate(secili_urunler, start=1):
        print(f"{idx}. {urun['ad']} - {urun['fiyat']:.2f} TL - Stok: {urun['stok']}")
    return secili_urunler


def urunu_sepete_ekle_islemi(secilen_urun, sepet):
    if secilen_urun["stok"] <= 0:
        print(f"Hata: '{secilen_urun['ad']}' icin istenilen urun adeti yok! (Mevcut Stok: 0)")
        return

    while True:
        adet_str = input(
            f"'{secilen_urun['ad']}' kac adet eklensin? (Mevcut Stok: {secilen_urun['stok']}, Iptal: 0): "
        ).strip()

        if not adet_str.isdigit():
            print("Hata: Gecersiz adet! Lutfen pozitif bir tam sayi girin.")
            continue

        adet = int(adet_str)
        if adet == 0:
            print("Ekleme iptal edildi.")
            return

        if adet > secilen_urun["stok"]:
            print(
                f"Hata: Istenilen urun adeti yok! En fazla {secilen_urun['stok']} adet alabilirsiniz."
            )
            continue

        secilen_urun["stok"] -= adet

        for kalem in sepet:
            if kalem["urun"] is secilen_urun:
                kalem["adet"] += adet
                print(
                    f"{adet} adet '{secilen_urun['ad']}' sepete eklendi. (Sepette: {kalem['adet']} | Kalan Stok: {secilen_urun['stok']})"
                )
                return

        sepet.append({"urun": secilen_urun, "adet": adet})
        print(
            f"{adet} adet '{secilen_urun['ad']}' sepete eklendi. (Kalan Stok: {secilen_urun['stok']})"
        )
        return


def sepete_urun_ekle(urunler, sepet):
    kategori_haritasi = {"1": "T-Shirt", "2": "Sweatshirt", "3": "Ceket"}

    while True:
        print("\n--- URUN EKLE (KATEGORI SEC) ---")
        print("1. T-Shirt")
        print("2. Sweatshirt")
        print("3. Ceket")
        print("4. Geri")

        kat_secim = input("Seciminiz: ").strip()
        if kat_secim == "4":
            return

        if kat_secim not in kategori_haritasi:
            print("Gecersiz kategori secimi! 1-4 arasi bir sayi girin.")
            continue

        kategori_adi = kategori_haritasi[kat_secim]
        while True:
            secili_urunler = kategori_urunlerini_listele(urunler, kategori_adi)
            if not secili_urunler:
                break

            urun_no_str = input("\nSepete eklenecek urun no (Geri icin 0): ").strip()
            if not urun_no_str.isdigit():
                print("Gecersiz giris! Sayi girin.")
                continue

            urun_no = int(urun_no_str)
            if urun_no == 0:
                break
            if urun_no < 1 or urun_no > len(secili_urunler):
                print(f"Gecersiz urun numarasi! 1-{len(secili_urunler)} arasi girin.")
                continue

            urunu_sepete_ekle_islemi(secili_urunler[urun_no - 1], sepet)
            #ikinci kısım bitti