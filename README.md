# 🎬 What I Watched?

Kendi izlediğin film ve dizileri poster görselleriyle birlikte kayıt altına alıp listeleyebileceğin, **Streamlit** tabanlı kişisel bir izleme takip uygulaması.

---

## ⚙️ Özellikler

- 🎥 Film ve dizi ekleme (isim, tür, yıl, IMDb puanı, poster)
- 🖼️ Poster yükleme ve kart görünümüyle listeleme
- 🗑️ Kayıt silme
- 📋 Salt okunur liste ekranı (misafir görünümü)
- 💾 SQLite ile kalıcı veri saklama

---

## 🗂️ Proje Yapısı

```
/
├── app.py                  # Uygulamanın giriş noktası
├── watched.db              # SQLite veri tabanı (otomatik oluşur)
└── src/
    ├── database.py         # Veri tabanı işlemleri (CRUD)
    ├── views.py            # Sayfa ve bileşen fonksiyonları
    └── img/                # Yüklenen poster görselleri
```

---

## 📱 Sayfalar & Sidebar

Uygulama sol taraftaki sidebar üzerinden iki sayfaya ayrılır:

### 📺 "I want see my series" — Liste Sayfası
Kayıtlı tüm film ve dizileri poster, tür, yıl ve IMDb puanıyla birlikte kart görünümünde listeler. Bu ekranda herhangi bir ekleme veya silme yapılamaz; yalnızca izlediklerini görmek için kullanılır.

### ➕ "I add something" — Yönetim Sayfası
İki bölümden oluşur:

- **Üst — Ekleme Formu:** İsim, tür (Film / Dizi), yıl, IMDb puanı ve poster yükleyerek yeni kayıt eklenir. Zorunlu alanlar: İsim, Tür, Poster.
- **Alt — Yönetim Kartları:** Mevcut tüm kayıtlar listelenir. Her kartın sağında 🗑️ butonuyla kayıt silinebilir.

---

## 🛠️ Kullanılan Teknolojiler

| Teknoloji | Kullanım Amacı |
|---|---|
| [Streamlit](https://streamlit.io) | Web arayüzü |
| SQLite (`sqlite3`) | Veri saklama |
| Pandas | Veri tabanı sonuçlarını DataFrame'e çevirme |
| UUID | Yüklenen görsellere benzersiz isim verme |

---

## 🚀 Kurulum

**1. Repoyu klonla**
```bash
git clone https://github.com/kullanici-adi/what-i-watched.git
cd what-i-watched
```

**2. Sanal ortam oluştur (opsiyonel ama önerilir)**
```bash
python -m venv venv
source venv/bin/activate      # macOS / Linux
venv\Scripts\activate         # Windows
```

**3. Bağımlılıkları yükle**
```bash
pip install streamlit pandas
```

**4. `src/img` klasörünü oluştur**
```bash
mkdir -p src/img
```

**5. Uygulamayı başlat**
```bash
streamlit run app.py
```

Uygulama otomatik olarak `http://localhost:8501` adresinde açılır. `watched.db` dosyası ilk çalıştırmada otomatik oluşturulur.

---

## 🗃️ Veri Tabanı Şeması

**Tablo adı:** `watched`

| Sütun | Tip | Açıklama |
|---|---|---|
| `id` | INTEGER | Otomatik artan birincil anahtar |
| `name` | TEXT | Film / dizi adı |
| `genre` | TEXT | Tür: `Film` veya `Serie` |
| `year` | INTEGER | Yapım yılı |
| `imdb` | REAL | IMDb puanı |
| `img_path` | TEXT | Poster görselinin dosya yolu |

---

## 📌 Notlar

- Poster görselleri `src/img/` klasörüne UUID ile yeniden adlandırılarak kaydedilir; dosya ismi çakışması olmaz.
- `sqlite3` bağlantısı `with` bloğuyla yönetildiği için her işlem sonrası bağlantı otomatik kapatılır.
- Kayıt silindiğinde sayfa `st.rerun()` ile yenilenerek liste güncellenir.

---

## 📄 Lisans

MIT