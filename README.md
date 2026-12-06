<div align="center">

# 💰 FinansApp Pro

**Gelir ve giderlerinizi kategorilere ayırarak takip eden, SQL Server destekli PyQt5 masaüstü uygulaması**

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)
![PyQt5](https://img.shields.io/badge/PyQt5-Qt%20Charts-41CD52?logo=qt&logoColor=white)
![SQL Server](https://img.shields.io/badge/MS%20SQL%20Server-Express-CC2927?logo=microsoftsqlserver&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Windows-0078D6?logo=windows&logoColor=white)

[Özellikler](#-özellikler) •
[Kurulum](#-kurulum) •
[Kullanım](#-kullanım) •
[Mimari](#-mimari-ve-çalışma-yapısı) •
[Veritabanı](#-veritabanı-şeması) •
[Yol Haritası](#-yol-haritası)

</div>

---

## 📖 Proje Hakkında

FinansApp Pro, kişisel bütçe yönetimi için geliştirilmiş bir masaüstü uygulamasıdır. Her kullanıcı yalnızca kendi kayıtlarını görür. Gelir ve harcamalar 11 kategoriden birine atanır; uygulama bu kayıtları **anlık istatistik kartları**, **filtrelenebilir bir geçmiş tablosu** ve **üç farklı grafik** ile analiz eder.

Tüm veriler **Microsoft SQL Server** üzerinde kalıcı olarak saklanır. Uygulama ilk çalıştığında ihtiyaç duyduğu tabloları kendisi oluşturur.

---

## ✨ Özellikler

### 👤 Kullanıcı Yönetimi
- **Ad soyad ile giriş:** Kayıtlı bir kullanıcı adı girildiğinde doğrudan oturum açılır.
- **Otomatik kayıt:** Veritabanında olmayan bir isim girildiğinde *"Yeni hesap oluşturulsun mu?"* sorusu çıkar; onaylanırsa hesap anında oluşturulur.
- **Büyük/küçük harf bağımsız:** İsimler büyük harfe çevrilerek saklanır; `emre budak` ile `EMRE BUDAK` aynı hesaptır.
- **Veri izolasyonu:** Her sorgu, oturumdaki kullanıcının kimliğiyle (`kullanici_id`) filtrelenir. Silme ve düzenleme işlemleri de yalnızca kullanıcının kendi kayıtlarında çalışır.
- **Güvenli çıkış:** Çıkış yapıldığında sekmeler kilitlenir, tablo ve kartlar sıfırlanır.

### 📊 Gösterge Paneli (İstatistik Kartları)
Giriş yapıldığında ve her kayıt işleminden sonra otomatik güncellenen dört kart:

| Kart | İçerik |
|---|---|
| 💚 **Bu Ay Gelir** | İçinde bulunulan aydaki toplam gelir |
| 🔴 **Bu Ay Gider** | İçinde bulunulan aydaki toplam harcama |
| 💰 **Net Bakiye** | Gelir − gider (pozitifse yeşil, negatifse kırmızı) |
| 📊 **Toplam Gider** | Tüm zamanlardaki toplam harcama |

### ➕ İşlem Ekleme
- **İşlem tipi:** Harcama veya Gelir
- **11 kategori:**

  | | | | |
  |---|---|---|---|
  | 🍔 Beslenme | 🔧 Araç-Gereç | 🎉 Eğlence | 💳 Borç |
  | ⛽ Akaryakıt | 🛍️ Alışveriş | 🏥 Sağlık | 📚 Eğitim |
  | 💰 Maaş | 📈 Yatırım | 🎁 Diğer | |

- **İsteğe bağlı not:** Her kayda 200 karaktere kadar açıklama eklenebilir.
- **Doğrulama:** Tutar boş ya da sayı dışı olamaz, kategori seçimi zorunludur.
- Kayıt tarihi otomatik olarak **işlemin girildiği gün** olarak atanır.

### 📋 Geçmiş ve Kayıt Yönetimi
- **Dört katmanlı filtre:** Ay · Yıl · Kategori · İşlem tipi (varsayılan: içinde bulunulan ay ve yıl)
- **Renkli tablo:** Gelirler yeşil, harcamalar kırmızı gösterilir; kayıtlar en yeniden eskiye sıralanır.
- **Düzenleme:** Seçili kaydın tipini, kategorisini, tutarını ve notunu bir diyalog penceresinde değiştirebilirsiniz.
- **Silme:** Onay penceresi ile güvenli kayıt silme.
- Her değişiklikten sonra tablo ve istatistik kartları otomatik yenilenir.

### 📈 Grafikler (Qt Charts)

| Grafik | Ne gösterir? | Filtre |
|---|---|---|
| 🥧 **Pasta Grafiği** | Harcamaların kategorilere göre dağılımı (dilimlerde tutar etiketleri) | Ay + Yıl |
| 📊 **Bar Grafiği** | Kategori bazında harcama, büyükten küçüğe sıralı | Ay + Yıl |
| 📈 **Aylık Trend** | Seçilen yıl boyunca gelir ve harcamanın ay ay karşılaştırması (çift çizgi) | Yıl |

Grafikler animasyonlu olarak çizilir.

### 🎨 Koyu / Açık Tema
- Uygulama **koyu temayla** açılır; başlıktaki düğmeyle tek tıkla açık temaya geçilebilir.
- Diyalog pencereleri ve grafik arka planı da seçili temaya uyum sağlar.

---

## 🛠️ Teknoloji Yığını

| Katman | Teknoloji | Görevi |
|---|---|---|
| Dil | **Python 3.8+** | Uygulama mantığı |
| Arayüz | **PyQt5** (`QtWidgets`) | Pencere, sekmeler, formlar, tablo |
| Grafik | **PyQtChart** (`PyQt5.QtChart`) | Pasta, bar ve çizgi grafikleri |
| Veritabanı | **Microsoft SQL Server** (Express) | Kalıcı veri saklama |
| Bağlantı | **pyodbc** + **ODBC Driver 17 for SQL Server** | Python ↔ SQL Server iletişimi |
| Stil | **Qt Style Sheets (QSS)** | Koyu ve açık tema |

---

## 🚀 Kurulum

### Gereksinimler
- **Windows** (bağlantı Windows kimlik doğrulamasıyla, `Trusted_Connection` üzerinden yapılır)
- **Python 3.8** veya üzeri
- **SQL Server Express** (ücretsiz) ve isteğe bağlı olarak **SQL Server Management Studio (SSMS)**
- **[ODBC Driver 17 for SQL Server](https://learn.microsoft.com/sql/connect/odbc/download-odbc-driver-for-sql-server)**

### 1. Projeyi klonlayın
```bash
git clone https://github.com/EmreBudak09/FinanceApp.git
cd FinanceApp
```

### 2. Python bağımlılıklarını yükleyin
```bash
pip install PyQt5 PyQtChart pyodbc
```
> 💡 İsterseniz önce bir sanal ortam oluşturun: `python -m venv venv` ve ardından `venv\Scripts\activate`

### 3. Veritabanını oluşturun
Uygulama tabloları kendisi oluşturur, ancak **veritabanının kendisi önceden var olmalıdır.** SSMS'te ya da `sqlcmd` ile şu komutu çalıştırın:
```sql
CREATE DATABASE FinansDB;
```

### 4. Sunucu adını ayarlayın
Bağlantı bilgisi `main.py` içindeki `db_hazirla()` metodunda tanımlıdır ve **geliştiricinin bilgisayar adına göre yazılmıştır.** Kendi SQL Server örneğinizin adıyla değiştirin:
```python
conn_str = (
    "Driver={ODBC Driver 17 for SQL Server};"
    "Server=DESKTOP-TMSN901\\SQLEXPRESS;"   # ← burayı değiştirin, örn: "Server=.\\SQLEXPRESS;"
    "Database=FinansDB;"
    "Trusted_Connection=yes;"
)
```
> Sunucu adınızı SSMS'in bağlantı ekranında ya da `sqlcmd -L` komutuyla görebilirsiniz. Yerel bir Express kurulumu için genellikle `.\SQLEXPRESS` veya `localhost\SQLEXPRESS` yeterlidir.

### 5. Uygulamayı başlatın
```bash
python main.py
```

---

## 🧭 Kullanım

1. **Giriş yapın:** Üstteki kutuya adınızı ve soyadınızı yazıp **🔑 Giriş Yap**'a basın (ya da Enter'a basın). İlk kez giriyorsanız hesap oluşturmanız istenir.
2. **İşlem ekleyin:** **➕ Ekle** sekmesinde tutarı girin, *Harcama* ya da *Gelir* seçin, bir kategori işaretleyin, isterseniz not ekleyip **Kaydet**'e basın.
3. **Geçmişi inceleyin:** **📋 Geçmiş** sekmesinde ay, yıl, kategori ve tip filtrelerini seçip **🔍 Filtrele**'ye basın. Bir satırı seçip **✏️ Düzenle** ya da **🗑️ Sil** ile kaydı yönetin.
4. **Analiz edin:** **📊 Grafikler** sekmesinde dönemi ve grafik türünü seçip **Grafiği Oluştur**'a basın.
5. **Tema değiştirin:** Sağ üstteki düğmeyle koyu ve açık tema arasında geçiş yapın.

---

## 🏗️ Mimari ve Çalışma Yapısı

Uygulama tek bir `FinanceApp` (`QMainWindow`) sınıfı etrafında kuruludur. Arayüz, veritabanı erişimi ve grafik üretimi bu sınıfın metotlarına ayrılmıştır.

```mermaid
flowchart TD
    A([python main.py]) --> B[FinanceApp oluşturulur]
    B --> C[_arayuz_olustur<br/>başlık · giriş paneli · kartlar · 3 sekme]
    B --> D[db_hazirla<br/>SQL Server bağlantısı + tablo kontrolü]
    B --> E[tema_uygula<br/>koyu tema]
    C --> F{Kullanıcı giriş yapar}
    F -->|kayıtlı| G[Oturum açılır]
    F -->|kayıtlı değil| H[Yeni hesap onayı] --> G
    G --> I[istatistikleri_guncelle]
    G --> J[gecmis_listele]
    G --> K[[➕ Ekle sekmesi]] -->|hareket_ekle| L[(hareketler)]
    G --> M[[📋 Geçmiş sekmesi]] -->|filtrele · düzenle · sil| L
    G --> N[[📊 Grafikler sekmesi]] -->|grafik_olustur| O[Pasta · Bar · Trend]
    L --> I
    L --> O
```

### Kod haritası (`main.py`)

| Bölüm | Metotlar | Görevi |
|---|---|---|
| **Temalar** | `DARK_THEME`, `LIGHT_THEME` | İki tema için QSS stil tanımları |
| **Arayüz kurulumu** | `_arayuz_olustur`, `_stat_kart`, `_stat_kart_guncelle` | Başlık çubuğu, giriş paneli, istatistik kartları |
| **Sekmeler** | `_sekme_harcama_ekle`, `_sekme_gecmis`, `_sekme_grafik` | Üç sekmenin arayüzü |
| **Veritabanı** | `db_hazirla` | Bağlantı, tabloların oluşturulması, eski şemalara sütun ekleme |
| **Oturum** | `kullanici_giris_kontrol`, `cikis_yap` | Giriş, otomatik kayıt, çıkış |
| **CRUD** | `hareket_ekle`, `gecmis_listele`, `kayit_duzenle`, `kayit_sil` | Kayıt ekleme, listeleme, güncelleme, silme |
| **Analiz** | `istatistikleri_guncelle`, `grafik_olustur`, `_pasta_grafik`, `_bar_grafik`, `_trend_grafik` | Kartlar ve grafikler |
| **Tema** | `tema_degistir`, `tema_uygula` | Koyu/açık tema geçişi |

### Öne çıkan teknik ayrıntılar
- **Parametreli sorgular:** Tüm SQL komutları `?` yer tutucularıyla çalışır; kullanıcı girdisi doğrudan sorguya eklenmez (SQL enjeksiyonuna karşı koruma).
- **Dinamik filtreleme:** `gecmis_listele` seçilen filtrelere göre `WHERE` koşullarını adım adım oluşturur.
- **Sunucu tarafında toplama:** İstatistik ve grafik verileri `SUM`, `GROUP BY` ve `CASE WHEN` ile doğrudan SQL Server'da hesaplanır.
- **Geriye dönük uyumluluk:** `db_hazirla`, eski bir veritabanında `tip` ve `not_alan` sütunları yoksa bunları otomatik olarak ekler.

---

## 🗄️ Veritabanı Şeması

Tablolar `db_hazirla()` tarafından, yoksa otomatik olarak oluşturulur.

```mermaid
erDiagram
    kullanicilar ||--o{ hareketler : "sahibidir"
    kullanicilar {
        INT id PK "IDENTITY(1,1)"
        NVARCHAR(100) ad_soyad UK "büyük harfle saklanır"
    }
    hareketler {
        INT id PK "IDENTITY(1,1)"
        INT kullanici_id FK
        NVARCHAR(20) tip "Harcama | Gelir"
        NVARCHAR(50) kategori
        INT tutar "TL"
        DATE tarih
        NVARCHAR(200) not_alan
    }
```

---

## 📁 Proje Yapısı

```
FinanceApp/
├── main.py          # Uygulamanın tamamı: temalar, arayüz, veritabanı, grafikler
├── README.md
├── .gitignore
└── .gitattributes
```

---

## ⚠️ Bilinen Sınırlamalar

Projeyi kullanmadan ya da geliştirmeden önce bilinmesi gerekenler:

- **Şifresiz giriş:** Kimlik doğrulama yalnızca ad soyada dayanır; aynı ismi bilen biri o hesaba erişebilir.
- **Sabit sunucu adı:** Bağlantı dizesi koda gömülüdür (bkz. [Kurulum 4. adım](#4-sunucu-adını-ayarlayın)).
- **Yalnızca tam sayı tutar:** Kuruşlu tutarlar (ör. `149,90`) kabul edilmez, veritabanında `INT` olarak saklanır.
- **Tarih seçilemez:** Her kayıt, girildiği günün tarihini alır; geçmiş tarihli işlem eklenemez.
- **Bağlantı hatası:** SQL Server'a bağlanılamazsa bir hata mesajı gösterilir, ancak uygulama açık kalır ve giriş denemesi başarısız olur.
- **Yıl aralığı:** Filtrelerde yalnızca son 3 yıl ile gelecek 1 yıl listelenir.

---

## 🗺️ Yol Haritası

- [ ] Bağlantı ayarlarını `config.ini` / `.env` dosyasına taşımak
- [ ] Şifreli (hash'lenmiş) kullanıcı girişi
- [ ] Kuruşlu tutar desteği (`DECIMAL(12,2)`)
- [ ] İşlem eklerken tarih seçici (`QDateEdit`)
- [ ] Aylık bütçe limiti ve aşım uyarısı
- [ ] Kayıtları Excel / CSV olarak dışa aktarma
- [ ] `requirements.txt` ve tek tıkla kurulum (PyInstaller ile `.exe`)
- [ ] SQLite desteği (SQL Server kurmadan çalışabilme)
- [ ] Kodun modüllere ayrılması (`ui/`, `db/`, `charts/`)

---

## 🤝 Katkıda Bulunma

Öneri ve katkılara açığım!

1. Projeyi fork'layın
2. Yeni bir dal oluşturun: `git checkout -b ozellik/yeni-ozellik`
3. Değişikliklerinizi commit'leyin: `git commit -m "Yeni özellik eklendi"`
4. Dalınızı gönderin: `git push origin ozellik/yeni-ozellik`
5. Bir Pull Request açın

Hata bildirimleri ve öneriler için [Issues](https://github.com/EmreBudak09/FinanceApp/issues) sayfasını kullanabilirsiniz.

---

## 👨‍💻 Geliştirici

**Emre Budak** · [@EmreBudak09](https://github.com/EmreBudak09)

<div align="center">

⭐ Projeyi beğendiyseniz yıldız vermeyi unutmayın!

</div>
# 💰 FinanceApp - Kişisel Finans ve Harcama Takip Sistemi

FinanceApp, kullanıcıların gelir ve giderlerini kategorize ederek takip etmelerini sağlayan, veri tabanı destekli ve görsel analiz imkanı sunan bir Python masaüstü uygulamasıdır. Özellikle aylık bütçe yönetimi yapmak isteyenler için pratik bir çözüm sunar.

## ✨ Öne Çıkan Özellikler

* **👤 Akıllı Kullanıcı Yönetimi:** * Uygulama açılışında kullanıcı adı sorgulama.
    * Veri tabanında kayıtlı olmayan kullanıcılar için otomatik "Yeni Üye Oluştur" seçeneği.
* **💸 Gelir ve Gider Takibi:** * Harcamaları **Akaryakıt, Eğlence, Gıda** gibi popüler kategorilere ayırabilme.
    * Her işleme özel tutar girişi ve detaylı açıklama/not ekleme desteği.
* **📊 Görsel Veri Analizi:** * Harcamalarınızı **Pasta (Pie Chart)** ve **Sütun (Bar Chart)** grafikleriyle anlık olarak görselleştirme.
    * Hangi kategoriye ne kadar bütçe ayrıldığını tek bakışta görme imkanı.
* **📅 Aylık Takip Sistemi:** * Aylık bazda sıfırlanan ve geçmiş hareketleri listeleyen düzenli yapı.

## 🛠️ Teknik Altyapı

* **Programlama Dili:** Python 3.x
* **Veri Tabanı:** MS SQL Server (ODBC Driver 17)
* **Grafik Kütüphanesi:** Matplotlib
* **Arayüz:** [Kullandığım kütüphaneler: PyQt5 / Sys / pyodbc / datetime ]



## 🚀 Kurulum ve Kullanım

1. **Projeyi Klonlayın:**
   ```bash
   git clone [https://github.com/EmreBudak09/FinanceApp.git](https://github.com/EmreBudak09/FinanceApp.git)
