# Konsol Tabanlı E-Ticaret Sipariş, Sepet ve Stok Yönetim Sistemi (`eticaret.py`)

Beykoz Üniversitesi **Programlama Temelleri ve Algoritma** dersi final projesi kapsamında Python ile geliştirilmiş, dosya tabanlı çalışan konsol e-ticaret, sepet, stok ve fatura yönetim uygulamasıdır.

* **Öğrenci:** Berat Teke (`2620260013`)
* **Bölüm:** Bilişim Teknolojileri / Meslek Yüksekokulu
* **Ders Sorumlusu:** Öğr. Gör. Abdullah ALAGÖZ
* **GitHub Repo:** <https://github.com/berattekee2008-tech/finalprojesi>
* **YouTube Tanıtım Videosu:** \[Video yüklendikten sonra link eklenecek\]

---

## Proje Özellikleri

* **Kategori Bazlı Ürün Listeleme:** `0: T-Shirt`, `1: Sweatshirt`, `2: Ceket` kategorilerini `urunler.txt` dosyasından okuyarak listeler.
* **Dinamik Stok Kontrolü ve İadesi:**
  * Sepete ürün eklendiğinde stok anında düşer (`secilen_urun["stok"] -= adet`).
  * Sepetten ürün silindiğinde veya azaltıldığında çıkarılan adet stoğa geri iade edilir (`+stok`).
  * Aynı ürün tekrar eklendiğinde sepette yeni satır açmak yerine mevcut kalemin adedi artırılır.
* **Girdi Doğrulama (Savunmacı Programlama):** Menü seçimleri, ürün numaraları ve adet girişleri `while` döngüleri ve `isdigit()` kontrolleriyle doğrulanır; yetersiz stok veya geçersiz girişlerde program çökmez.
* **Fiyatlandırma ve Kampanya Motoru (`sepet_tutari_hesapla`):**
  * **Kampanya İndirimi:** Ara toplam `2500.00 TL` ve üzerindeyse `%5` indirim uygulanır.
  * **Kupon Sistemi:** `LORD5` – `LORD25` kupon kodları desteklenir.
  * **KDV:** İndirimli tutar üzerinden `%10` KDV hesaplanır.
  * **Kargo:** KDV dahil tutar `1500.00 TL` ve üzerindeyse **Ücretsiz**, altındaysa `79.90 TL` eklenir.
* **Kalıcı Dosya Yönetimi (`flush` + `fsync`):**
  * Onaylanan siparişler `FTR-1001` formatında ekrana basılır ve `siparisler.txt` dosyasına eklenir (`"a"` modu).
  * Güncel stoklar `urunler.txt` dosyasına güvenli biçimde yazılır (`"w"` modu + `os.fsync`).
* **Çıkış Uyarısı:** Menüden `5 (Çıkış)` seçildiğinde kaydedilmemiş sepet varsa kullanıcı uyarılır.

---

## Dosya Yapısı

```text
finalprojesi/
├── eticaret.py       # Ana Python uygulaması
├── urunler.txt       # Ürün kataloğu ve güncel stoklar (kod,ad,fiyat,stok)
├── siparisler.txt    # Onaylanan sipariş faturalarının kalıcı kaydı
└── README.md         # Proje dokümantasyonu
```

---

## Kullanılan Sabitler

| Sabit Adı | Değer | Açıklama |
| :--- | :--- | :--- |
| `INDIRIM_LIMITI` | `2500.0` | %5 kampanya indirimi için alt sınır (TL) |
| `INDIRIM_ORANI` | `0.05` | Kampanya indirim oranı (%5) |
| `KDV_ORANI` | `0.10` | Katma Değer Vergisi oranı (%10) |
| `UCRETSIZ_KARGO_LIMITI` | `1500.0` | Ücretsiz kargo için KDV dahil alt sınır (TL) |
| `KARGO_UCRETI` | `79.90` | Limit altı siparişlerde uygulanan kargo ücreti (TL) |

---

## Kurulum ve Çalıştırma

Herhangi bir harici kütüphane gerektirmez. **Python 3.x** kurulu olması yeterlidir.

1. Repoyu klonlayın veya dosyaları indirin:

   ```bash
   git clone https://github.com/berattekee2008-tech/finalprojesi.git
   cd finalprojesi
   ```
2. Uygulamayı başlatın:

   ```bash
   python eticaret.py
   ```

---

## `urunler.txt` Formatı

Her satır virgülle ayrılmış 4 alandan oluşur:

```text
kategori_kodu,urun_adi,birim_fiyat,stok
```

**Örnek:**

```text
0,Oversize Pamuklu T-Shirt,349.90,22
1,Krem Rengi Kanguru Cepli Hoodie Sweatshirt,790.00,11
2,Bej Suet Bomber Ceket,1449.00,9
```

---

## Sistem Test Senaryoları

| No | Test Senaryosu | Beklenen Çıktı | Durum |
| :---: | :--- | :--- | :---: |
| 1 | Kategori Listeleme ve Sepete Ekleme | Ürün sepete eklenir; stok 22'den 21'e düşer | Başarılı |
| 2 | Sepetten Ürün Silme ve Stok İadesi | Ürün çıkarılır; `+1 stok iade` ile stok 8'den 9'a döner | Başarılı |
| 3 | Yetersiz Stok / Geçersiz Adet Kontrolü | Hata mesajı basılır, stok değişmez, yeniden adet sorulur | Başarılı |
| 4 | Standart Sipariş (KDV ve Kargo) | 349.90 TL + %10 KDV + 79.90 TL kargo = 464.79 TL fatura | Başarılı |
| 5 | Çoklu Ürün, %5 İndirim ve Ücretsiz Kargo | 2500 TL+ sepete %5 indirim, %10 KDV ve 0.00 TL kargo | Başarılı |
| 6 | Dosya Kalıcılığı ve Çıkış Uyarısı | `urunler.txt` güncellenir, çıkışta uyarı mesajı gösterilir | Başarılı |

---

## Gelecekte Yapılabilecek Geliştirmeler

* Fatura numarası sayacının program açılışında `siparisler.txt` üzerinden okunması
* Kuponların tek kullanımlık olarak işaretlenmesi
* Düz metin dosyaları yerine JSON veya SQLite veritabanına geçiş
* Otomatik birim testlerinin (`pytest`) eklenmesi