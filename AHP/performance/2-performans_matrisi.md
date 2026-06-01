# Performans Matrisi — Adım Adım Açıklama

## Genel Bakış

AHP ile kriter ağırlıkları belirlendikten sonra sıra, her aday lokasyonun bu kriterlere göre puanlanmasına gelir. Bu aşamada şu sorular yanıtlanır:

- Her lokasyon her kriterde ne kadar iyi?
- Farklı ölçekteki puanlar nasıl karşılaştırılabilir hale getirilir?
- Ağırlıklar ile puanlar nasıl birleştirilir?

---

## Adım 1 — Kriter Türlerinin Belirlenmesi

Her kriter iki türden biri olarak sınıflandırılır:

| Tür | Açıklama | Bu Çalışmadaki Kriterler |
|-----|----------|--------------------------|
| **Benefit (Fayda)** | Yüksek puan iyidir | K1-Su, K2-Nektar, K4-Güneş, K8-Ulaşım, K9-Ağaç |
| **Cost (Maliyet)** | Düşük puan iyidir | K3-Rüzgar, K5-İlaç, K6-Komşu, K7-Rakım, K10-Yaban, K11-Engebelilik, K12-Rakip, K13-Hırsızlık, K14-Sel |

> **Önemli:** Ham performans matrisinde her iki tür için de 1–9 skalası kullanılır. Cost kriterlerinde **yüksek puan kötü durumu** temsil eder. Örneğin K5-İlaç riski için 9 puan = çok yüksek risk = kötü.

---

## Adım 2 — Ham Performans Matrisi

Her lokasyona her kriter için 1–9 arası ham puan verilir. Puanlar aşağıdaki senaryolara göre belirlenmiştir:

| Lokasyon | Senaryo |
|----------|---------|
| **A** | Dengeli, ortalama bir köy konumu |
| **B** | Yüksekte, rüzgarlı, ulaşımı zor |
| **C** | Tarım arazisine yakın, ilaç riski yüksek |
| **D** | Vadide, suya yakın fakat sel riski var |
| **E** | İdeal'e yakın, nektar zengin fakat rakip arıcı yoğun |

### Ham Puanlar (1–9 skalası)

|       | K1 | K2 | K3 | K4 | K5 | K6 | K7 | K8 | K9 | K10 | K11 | K12 | K13 | K14 |
|-------|----|----|----|----|----|----|----|----|----|----|-----|-----|-----|-----|
| **A** |  6 |  6 |  4 |  6 |  3 |  3 |  5 |  7 |  5 |  3 |   3 |   3 |   4 |   2 |
| **B** |  3 |  5 |  8 |  7 |  2 |  2 |  8 |  2 |  4 |  6 |   7 |   2 |   2 |   2 |
| **C** |  7 |  8 |  3 |  7 |  9 |  7 |  3 |  8 |  3 |  2 |   2 |   5 |   6 |   4 |
| **D** |  9 |  7 |  3 |  5 |  3 |  4 |  4 |  6 |  7 |  5 |   4 |   4 |   5 |   9 |
| **E** |  7 |  9 |  3 |  8 |  2 |  3 |  5 |  7 |  6 |  3 |   3 |   8 |   4 |   2 |

---

## Adım 3 — Normalizasyon

Farklı birimlerdeki ve farklı yönlerdeki puanları 0–1 aralığına getirmek için normalizasyon uygulanır.

### Formüller

**Benefit kriteri için:**

```
norm[i][j] = x[i][j] / max(x[:][j])
```

**Cost kriteri için:**

```
norm[i][j] = min(x[:][j]) / x[i][j]
```

Her iki formül de en iyi lokasyona **1.000**, en kötüsüne daha düşük bir değer verir.

### Normalize Edilmiş Matris

|       | K1    | K2    | K3    | K4    | K5    | K6    | K7    | K8    | K9    | K10   | K11   | K12   | K13   | K14   |
|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|
| **A** | 0.667 | 0.667 | 0.750 | 0.750 | 0.667 | 0.667 | 0.600 | 0.875 | 0.714 | 0.667 | 0.667 | 0.667 | 0.500 | 1.000 |
| **B** | 0.333 | 0.556 | 0.375 | 0.875 | 1.000 | 1.000 | 0.375 | 0.250 | 0.571 | 0.333 | 0.286 | 1.000 | 1.000 | 1.000 |
| **C** | 0.778 | 0.889 | 1.000 | 0.875 | 0.222 | 0.286 | 1.000 | 1.000 | 0.429 | 1.000 | 1.000 | 0.400 | 0.333 | 0.500 |
| **D** | 1.000 | 0.778 | 1.000 | 0.625 | 0.667 | 0.500 | 0.750 | 0.750 | 1.000 | 0.400 | 0.500 | 0.500 | 0.400 | 0.222 |
| **E** | 0.778 | 1.000 | 1.000 | 1.000 | 1.000 | 0.667 | 0.600 | 0.875 | 0.857 | 0.667 | 0.667 | 0.250 | 0.500 | 1.000 |

---

## Adım 4 — Ağırlıklı Toplam Skor

Her lokasyonun nihai skoru, normalize edilmiş puanların AHP ağırlıklarıyla çarpılıp toplanmasıyla elde edilir:

```
Skor(j) = Σ [ w(i) × norm[j][i] ]   i = 1, 2, ..., 14
```

### Kullanılan AHP Ağırlıkları

| Kriter | Ağırlık |
|--------|---------|
| K1 - Su | 0.0900 |
| K2 - Nektar | 0.1655 |
| K3 - Rüzgar | 0.0500 |
| K4 - Güneş | 0.0859 |
| K5 - İlaç riski | 0.1521 |
| K6 - Komşu | 0.0152 |
| K7 - Rakım | 0.0578 |
| K8 - Ulaşım | 0.1218 |
| K9 - Ağaç | 0.0243 |
| K10 - Yaban hayvan | 0.0773 |
| K11 - Engebelilik | 0.0183 |
| K12 - Rakip arıcı | 0.0300 |
| K13 - Hırsızlık | 0.0418 |
| K14 - Sel | 0.0699 |

### Nihai Sıralama

| Sıra | Lokasyon | Skor |
|------|----------|------|
| **1 ✓** | **E — İdeal/Rakipli** | **0.8578** |
| 2 | C — Tarım/İlaçlı | 0.7269 |
| 3 | A — Dengeli Köy | 0.7169 |
| 4 | D — Vadi/Sel Riskli | 0.6777 |
| 5 | B — Yüksek/Rüzgarlı | 0.6219 |

---

## Sonuçların Yorumu

**E noktası** birinci çıkmıştır. Bunun temel nedenleri:

- En yüksek nektar puanı (K2 = 9) → ağırlığı 0.1655 ile en önemli kriter
- En düşük ilaç riski (K5 = 2) → ağırlığı 0.1521 ile ikinci en önemli kriter
- İyi ulaşım skoru (K8 = 7) → üçüncü en önemli kriter

Rakip arıcı yoğunluğu (K12 = 8) olumsuz olsa da bu kriterin ağırlığı (0.0300) düşük olduğundan sonucu belirleyici ölçüde etkilememiştir.

**B noktası** son sıradadır. Yüksek rüzgar (K3 = 8) ve kötü ulaşım (K8 = 2) birlikte iki kritik kriteri birden olumsuz etkilemiş; yüksek rakım (K7 = 8) da buna eklenmiştir.

---

## Özet Akış

```
Ham Performans Matrisi (5 × 14)
           ↓
  Kriter Türü Belirleme
  (Benefit / Cost)
           ↓
     Normalizasyon
  benefit → x / max(x)
  cost    → min(x) / x
           ↓
  Normalize Matris (0–1 arası)
           ↓
  AHP Ağırlıkları ile Çarp
           ↓
  Ağırlıklı Toplam Skor
           ↓
       Sıralama ✓
```
