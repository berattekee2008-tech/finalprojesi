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
            def sepet_tutari_hesapla(sepet, aktif_kupon=None):
    ara_toplam = sum(kalem["urun"]["fiyat"] * kalem["adet"] for kalem in sepet)
    if ara_toplam >= INDIRIM_LIMITI:
        indirim_tutari = ara_toplam * INDIRIM_ORANI
    else:
        indirim_tutari = 0.0

    kupon_indirimi = 0.0
    if aktif_kupon and aktif_kupon.get("kod") and ara_toplam > 0:
        mevcut_tutar = ara_toplam - indirim_tutari
        kupon_indirimi = mevcut_tutar * aktif_kupon["oran"]

    indirimli_tutar = max(0.0, ara_toplam - indirim_tutari - kupon_indirimi)
    kdv_tutari = indirimli_tutar * KDV_ORANI
    kdv_dahil_tutar = indirimli_tutar + kdv_tutari

    if kdv_dahil_tutar >= UCRETSIZ_KARGO_LIMITI or kdv_dahil_tutar == 0:
        kargo_tutari = 0.0
    else:
        kargo_tutari = KARGO_UCRETI

    genel_toplam = kdv_dahil_tutar + kargo_tutari
    return {
        "ara_toplam": ara_toplam,
        "indirim_tutari": indirim_tutari,
        "kupon_kodu": aktif_kupon["kod"] if aktif_kupon else None,
        "kupon_oran": aktif_kupon["oran"] if aktif_kupon else 0.0,
        "kupon_indirimi": kupon_indirimi,
        "kdv_tutari": kdv_tutari,
        "kargo_tutari": kargo_tutari,
        "genel_toplam": genel_toplam,
    }


def sepet_icerigini_yazdir(sepet, aktif_kupon=None):
    print("\n--- SEPETIM ---")
    if not sepet:
        print("Sepetiniz su an bos.")
        return sepet_tutari_hesapla([], aktif_kupon)

    for idx, kalem in enumerate(sepet, start=1):
        urun = kalem["urun"]
        adet = kalem["adet"]
        satir_toplam = urun["fiyat"] * adet
        print(
            f"{idx}. {urun['ad']} | Adet: {adet} | Birim: {urun['fiyat']:.2f} TL | Toplam: {satir_toplam:.2f} TL"
        )

    ozet = sepet_tutari_hesapla(sepet, aktif_kupon)
    print(f"\nAra Toplam: {ozet['ara_toplam']:.2f} TL")
    if ozet["indirim_tutari"] > 0:
        print(f"Indirim (%5 - {INDIRIM_LIMITI:.0f} TL uzeri): -{ozet['indirim_tutari']:.2f} TL")
    else:
        print(f"Indirim: 0.00 TL ({INDIRIM_LIMITI:.0f} TL uzerine %5 indirim)")

    if ozet["kupon_kodu"]:
        yuzde_str = int(ozet["kupon_oran"] * 100)
        print(f"Kupon ({ozet['kupon_kodu']} - %{yuzde_str}): -{ozet['kupon_indirimi']:.2f} TL")

    print(f"KDV (%{int(KDV_ORANI * 100)}): {ozet['kdv_tutari']:.2f} TL")

    if ozet["kargo_tutari"] == 0:
        print(f"Kargo: Ucretsiz ({UCRETSIZ_KARGO_LIMITI:.0f} TL uzeri)")
    else:
        print(f"Kargo: {ozet['kargo_tutari']:.2f} TL ({UCRETSIZ_KARGO_LIMITI:.0f} TL uzeri ucretsiz)")

    print(f"Genel Toplam: {ozet['genel_toplam']:.2f} TL")
    return ozet


def sepeti_goruntule(sepet, aktif_kupon):
    while True:
        sepet_icerigini_yazdir(sepet, aktif_kupon)
        print("\n1. Urun Sil")
        print("2. Geri")
        secim = input("Seciminiz: ").strip()
        if secim == "1":
            sepetten_urun_sil(sepet, aktif_kupon)
        elif secim == "2":
            break
        else:
            print("Gecersiz giris! 1 veya 2 tuslayin.")


def sepetten_urun_sil(sepet, aktif_kupon=None):
    if not sepet:
        print("\nSepetiniz zaten bos, silinecek urun yok.")
        return

    while True:
        if not sepet:
            print("\nSepette baska urun kalmadi.")
            break

        sepet_icerigini_yazdir(sepet, aktif_kupon)
        sil_no_str = input("\nSilmek/azaltmak istediginiz urun no (Geri icin 0): ").strip()
        if not sil_no_str.isdigit():
            print("Gecersiz giris! Sayi girin.")
            continue

        sil_no = int(sil_no_str)
        if sil_no == 0:
            break
        if sil_no < 1 or sil_no > len(sepet):
            print(f"Gecersiz sepet numarasi! 1-{len(sepet)} arasi girin.")
            continue

        hedef = sepet[sil_no - 1]
        adet_str = input(
            f"Kac adet cikarilsin? (Sepetteki adet: {hedef['adet']}, Iptal: 0): "
        ).strip()
        if not adet_str.isdigit():
            print("Gecersiz adet! Sayi girin.")
            continue

        sil_adet = int(adet_str)
        if sil_adet == 0:
            print("Silme iptal edildi.")
            continue

        if sil_adet >= hedef["adet"]:
            cikarilan = hedef["adet"]
            hedef["urun"]["stok"] += cikarilan
            sepet.pop(sil_no - 1)
            print(
                f"'{hedef['urun']['ad']}' sepetten tamamen cikarildi. (+{cikarilan} stok iade | Guncel Stok: {hedef['urun']['stok']})"
            )
        else:
            hedef["adet"] -= sil_adet
            hedef["urun"]["stok"] += sil_adet
            print(
                f"'{hedef['urun']['ad']}' adedi {sil_adet} azaltildi. (Kalan Adet: {hedef['adet']} | +{sil_adet} stok iade | Guncel Stok: {hedef['urun']['stok']})"
            )
            #üçüncü kısım bitti
            def fatura_metni_olustur(sepet, ozet, fatura_no, tarih_saat):
    satirlar = [
        "=" * 54,
        "                     FATURA DETAYI",
        "=" * 54,
        f"Fatura No : {fatura_no}",
        f"Tarih/Saat: {tarih_saat}",
        "-" * 54,
    ]
    for idx, kalem in enumerate(sepet, start=1):
        urun = kalem["urun"]
        adet = kalem["adet"]
        satir_toplam = urun["fiyat"] * adet
        satirlar.append(
            f"{idx}. {urun['ad']} | {adet} x {urun['fiyat']:.2f} TL = {satir_toplam:.2f} TL"
        )
    satirlar.extend([
        "-" * 54,
        f"Ara Toplam  : {ozet['ara_toplam']:.2f} TL",
        f"Indirim     : -{ozet['indirim_tutari']:.2f} TL",
    ])
    if ozet["kupon_kodu"]:
        yuzde_str = int(ozet["kupon_oran"] * 100)
        satirlar.append(f"Kupon ({ozet['kupon_kodu']} - %{yuzde_str}): -{ozet['kupon_indirimi']:.2f} TL")
    satirlar.append(f"KDV (%{int(KDV_ORANI * 100)})   : {ozet['kdv_tutari']:.2f} TL")
    if ozet["kargo_tutari"] == 0:
        satirlar.append("Kargo       : Ucretsiz (0.00 TL)")
    else:
        satirlar.append(f"Kargo       : {ozet['kargo_tutari']:.2f} TL")
    satirlar.extend([
        f"GENEL TOPLAM: {ozet['genel_toplam']:.2f} TL",
        "=" * 54,
    ])
    return "\n".join(satirlar)


def siparisi_dosyaya_kaydet(fatura_metni, dosya_adi=SIPARISLER_DOSYASI):
    with open(dosya_adi, "a", encoding="utf-8") as dosya:
        dosya.write(fatura_metni + "\n\n")
        dosya.flush()
        os.fsync(dosya.fileno())


def fatura_yazdir(sepet, ozet):
    global FATURA_SAYACI
    FATURA_SAYACI += 1
    fatura_no = f"FTR-{FATURA_SAYACI}"
    tarih_saat = datetime.datetime.now().strftime("%d.%m.%Y %H:%M:%S")
    fatura_metni = fatura_metni_olustur(sepet, ozet, fatura_no, tarih_saat)
    print("\n" + fatura_metni)
    siparisi_dosyaya_kaydet(fatura_metni)


def sepeti_satin_al(urunler, sepet, aktif_kupon):
    if not sepet:
        print("\nSepetiniz bos, satin alinacak urun yok.")
        return

    sepet_icerigini_yazdir(sepet, aktif_kupon)

    kupon_soru = input("\nIndirim kuponu kullanmak ister misiniz? (evet/h): ").strip().lower()
    if kupon_soru in ("evet", "e"):
        kod = input("Kodu giriniz: ").strip().upper()
        if kod in INDIRIM_KUPONLARI:
            aktif_kupon["kod"] = kod
            aktif_kupon["oran"] = INDIRIM_KUPONLARI[kod]["oran"]
            aktif_kupon["aciklama"] = INDIRIM_KUPONLARI[kod]["aciklama"]
            print(f"'{kod}' kuponu uygulandi ({INDIRIM_KUPONLARI[kod]['aciklama']}).")
        else:
            print("Gecersiz indirim kuponu! Kupon uygulanmadan devam ediliyor.")
    elif kupon_soru in ("h", "hayir"):
        print("Kupon kullanilmadan isleme devam ediliyor.")
    else:
        print("Gecersiz yanit, kupon kullanilmadan isleme devam ediliyor.")

    ozet = sepet_icerigini_yazdir(sepet, aktif_kupon)
    onay = input(
        f"\n{ozet['genel_toplam']:.2f} TL tutarindaki siparisi onayliyor musunuz? (E/H): "
    ).strip().lower()
    if onay in ("e", "evet"):
        fatura_yazdir(sepet, ozet)
        stoklari_dosyaya_kaydet(urunler)
        sepet.clear()
        aktif_kupon["kod"] = None
        aktif_kupon["oran"] = 0.0
        aktif_kupon["aciklama"] = ""
        print(f"\nSatin alma islemi tamamlandi! Kayit yolu: {SIPARISLER_DOSYASI}")
    else:
        print("\nSatin alma islemi iptal edildi.")


def sepet_menusu(urunler, sepet, aktif_kupon):
    while True:
        print("\n--- SEPET MENUSU ---")
        print("1. Sepeti Goruntule")
        print("2. Urun Ekle")
        print("3. Urun Sil")
        print("4. Satin Al")
        print("5. Geri")

        secim = input("Seciminiz: ").strip()
        if not secim.isdigit():
            print("Gecersiz giris! Sayi girin.")
            continue

        secim = int(secim)
        if secim == 1:
            sepeti_goruntule(sepet, aktif_kupon)
        elif secim == 2:
            sepete_urun_ekle(urunler, sepet)
        elif secim == 3:
            sepetten_urun_sil(sepet, aktif_kupon)
        elif secim == 4:
            sepeti_satin_al(urunler, sepet, aktif_kupon)
        elif secim == 5:
            break
        else:
            print("Gecersiz secim!")


def kategori_urunlerini_goster(urunler, sepet, aktif_kupon, kategori_adi):
    while True:
        secili_urunler = kategori_urunlerini_listele(urunler, kategori_adi)
        if not secili_urunler:
            return

        print("\nSepete eklemek icin urun numarasini girin, geri donmek icin 0 tuslayin.")
        secim = input("Seciminiz: ").strip()
        if not secim.isdigit():
            print("Gecersiz giris! Sayi girin.")
            continue

        secim_int = int(secim)
        if secim_int == 0:
            return
        if secim_int < 1 or secim_int > len(secili_urunler):
            print(f"Gecersiz secim! 1-{len(secili_urunler)} arasi urun no veya geri icin 0 girin.")
            continue

        urunu_sepete_ekle_islemi(secili_urunler[secim_int - 1], sepet)


def ana_menu(urunler, sepet, aktif_kupon):
    if len(urunler) == 0:
        print("Gosterilecek urun bulunamadi.")
        return

    while True:
        print("\n--- KATEGORILER ---")
        print("1. T-Shirt")
        print("2. Sweatshirt")
        print("3. Ceket")
        print("4. Sepet")
        print("5. Cikis")

        secim = input("Seciminiz: ").strip()
        if not secim.isdigit():
            print("Gecersiz giris! Sayi girin.")
            continue

        secim = int(secim)
        if secim == 1:
            kategori_urunlerini_goster(urunler, sepet, aktif_kupon, "T-Shirt")
        elif secim == 2:
            kategori_urunlerini_goster(urunler, sepet, aktif_kupon, "Sweatshirt")
        elif secim == 3:
            kategori_urunlerini_goster(urunler, sepet, aktif_kupon, "Ceket")
        elif secim == 4:
            sepet_menusu(urunler, sepet, aktif_kupon)
        elif secim == 5:
            print("""
            Sepetiniz Kaydedilmeden Cikis yapiliyor...""")
            break
        else:
            print("Gecersiz secim!")


urun_listesi = urunleri_oku()
sepet_listesi = []
kupon_durumu = {"kod": None, "oran": 0.0, "aciklama": ""}
ana_menu(urun_listesi, sepet_listesi, kupon_durumu)