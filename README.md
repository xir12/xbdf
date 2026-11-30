<div align="center">

# 🎂 xbdf

**Doğum tarihinden haftanın gününü bulan Python kütüphanesi**

[![PyPI](https://img.shields.io/pypi/v/xbdf?style=for-the-badge&logo=pypi&logoColor=white)](https://pypi.org/project/xbdf/)
![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Yapan](https://img.shields.io/badge/yapan-Xir-8A2BE2?style=for-the-badge)

*"Hangi gün doğdum?" sorusuna Xir denklemiyle cevap.*

</div>

---

## ✨ Özellikler

- 📅 **Gün bulma:** Doğum tarihinin haftanın hangi gününe denk geldiğini bulur.
- 🧮 **Xir denklemi:** Hesaplama mantığı sıfırdan yazıldı.
- 📍 **Bugünü referans alır:** Bugünün gününden geriye doğru hesaplar.

## 📦 Kurulum

```bash
pip install xbdf
```

## 🚀 Kullanım

```python
from xbdf import xbdf

# Doğum: 2 Ocak 2000, bugün: 29 Kasım 2026 Pazar (6)
print(xbdf(2, 1, 2000, 29, 11, 2026, 6))  # pazar
```


### Parametreler

`xbdf(dg, da, dy, bg, ba, by, b_hg)`

Hepsi tam sayıdır ve tarihler **gün, ay, yıl** sırasıyla yazılır.

| Parametre | Anlamı | Geçerli değer |
|:---:|---|---|
| `dg` | Doğum günü | 1 - ayın son günü |
| `da` | Doğum ayı | 1 - 12 |
| `dy` | Doğum yılı | 1583 ve sonrası |
| `bg` | Bugünün günü | 1 - ayın son günü |
| `ba` | Bugünün ayı | 1 - 12 |
| `by` | Bugünün yılı | Doğum tarihinden önce olamaz |
| `b_hg` | Bugün haftanın hangi günü | 0 - 6 (kontrol edilmez) |

### 🔢 `b_hg` 0'dan başlar

| `b_hg` | Gün | Dönen metin |
|:---:|---|---|
| `0` | Pazartesi | `"pazartesi"` |
| `1` | Salı | `"salı"` |
| `2` | Çarşamba | `"carsamba"` |
| `3` | Perşembe | `"persembe"` |
| `4` | Cuma | `"cuma"` |
| `5` | Cumartesi | `"cumartesi"` |
| `6` | Pazar | `"pazar"` |

> Pazartesi `1` değil **`0`**, pazar ise **`6`**. Python'daki `date.today().weekday()` de aynı sırayı kullanır.



# Notlar 
- Doğum yılı **1583'ten önce** olamaz
- `b_hg` değeri **0-6 dışında** olmaz

**Neden 1583?** Kütüphane Gregoryen takvimin artık yıl kurallarını kullanır. Bu takvim 1582'de yürürlüğe girdi; ilk tam yılı 1583'tür.

**Artık yıl kuralı:** Yıl 4'e bölünmeli; 100'e bölünüyorsa 400'e de bölünmelidir.

## ⚙️ Nasıl çalışır?

| Adım | Yapılan iş |
|:---:|---|
| 1️⃣ | Doğum tarihinden bugüne kadar geçen günler sayılır |
| 2️⃣ | Bugünün haftanın hangi günü olduğu referans alınır |
| 3️⃣ | Gün farkından doğum günü bulunur |

## 🤝 Katkı

Hata bulursan ya da bir fikrin varsa **Issue** aç veya **Pull Request** gönder.

---

<div align="center">

⭐ Beğendiysen yıldız bırakmayı unutma!

**Xir** tarafından yazıldı

</div>
