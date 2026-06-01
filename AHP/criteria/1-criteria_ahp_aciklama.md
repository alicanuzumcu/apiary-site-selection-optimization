# AHP (Analitik Hiyerarşi Süreci) — Adım Adım Açıklama

## Genel Bakış

AHP, birden fazla kritere göre en iyi alternatifi seçmek için kullanılan çok kriterli bir karar verme yöntemidir. Temel mantığı şudur: **her kriteri diğeriyle bire bir karşılaştır, tutarlı bir ağırlık vektörü elde et.**

---

## Adım 1 — Kriterleri ve Yaklaşık Ağırlıkları Belirle

İlk olarak karar vericinin öncelik sırasına göre her kritere yaklaşık bir ağırlık atanır. Bu ağırlıklar normalize edilerek toplamları 1'e eşitlenir.

**Bu çalışmada kullanılan kriterler ve yaklaşık ağırlıklar:**

| Sıra | Kriter              | Yaklaşık Ağırlık |
|------|---------------------|------------------|
| 1    | K2 - Nektar         | 0.175            |
| 2    | K5 - İlaç riski     | 0.146            |
| 3    | K8 - Ulaşım         | 0.117            |
| 4    | K1 - Su             | 0.097            |
| 5    | K4 - Güneş          | 0.087            |
| 6    | K10 - Yaban hayvan  | 0.078            |
| 7    | K14 - Sel riski     | 0.068            |
| 8    | K7 - Rakım          | 0.058            |
| 9    | K3 - Rüzgar         | 0.049            |
| 10   | K13 - Hırsızlık     | 0.039            |
| 11   | K12 - Rakip arıcı   | 0.029            |
| 12   | K9 - Ağaç           | 0.024            |
| 13   | K11 - Engebelilik   | 0.019            |
| 14   | K6 - Komşu          | 0.015            |

---

## Adım 2 — İkili Karşılaştırma Matrisi

AHP'nin özü her kriteri diğeriyle bire bir karşılaştırmaktır. Karşılaştırmalar **Saaty skalası** ile yapılır:

| Değer | Anlamı |
|-------|--------|
| 1     | İki kriter eşit derecede önemli |
| 3     | Biri diğerine göre biraz daha önemli |
| 5     | Biri diğerine göre belirgin şekilde daha önemli |
| 7     | Biri diğerine göre çok daha önemli |
| 9     | Biri diğerine göre kesinlikle daha önemli |
| 2, 4, 6, 8 | Ara değerler |

### Matris Kuralları

- Köşegen değerleri her zaman **1**'dir (kriter kendisiyle karşılaştırılır).
- Matris **tersine simetrik**tir: eğer `a[i][j] = 5` ise `a[j][i] = 1/5`.
- n kriter için toplam **(n × (n-1)) / 2** ikili karşılaştırma yapılır. Bu çalışmada n=14 olduğundan **91 karşılaştırma** yapılmıştır.

### Saaty Skalasına Yuvarlama

Ağırlık oranları hesaplanarak en yakın Saaty değerine yuvarlanır:

```
a[i][j] = round_to_saaty(w_i / w_j)
```

**Örnek 1:** K2 (0.175) ile K5 (0.146)
```
0.175 / 0.146 = 1.19  →  Saaty: 1  (neredeyse eşit önemli)
```

**Örnek 2:** K2 (0.175) ile K6 (0.015)
```
0.175 / 0.015 = 11.67  →  Saaty: 9  (K2 kesinlikle daha önemli, tavan değer 9)
```

---

## Adım 3 — Öncelik Vektörünün Hesaplanması

İkili karşılaştırma matrisi oluşturulduktan sonra nihai kriter ağırlıkları şu şekilde hesaplanır:

**3.1. Sütun Normalizasyonu**

Her sütundaki değerler o sütunun toplamına bölünür:

```
a_norm[i][j] = a[i][j] / sum(a[:][j])
```

**3.2. Öncelik Vektörü**

Normalize edilmiş matrisin her satırının ortalaması alınır. Bu değerler **nihai kriter ağırlıklarını** verir:

```
w[i] = mean(a_norm[i][:])
```

### Elde Edilen Ağırlıklar

| Sıra | Kriter              | Nihai Ağırlık |
|------|---------------------|---------------|
| 1    | K2 - Nektar         | 0.1655        |
| 2    | K5 - İlaç riski     | 0.1521        |
| 3    | K8 - Ulaşım         | 0.1218        |
| 4    | K1 - Su             | 0.0900        |
| 5    | K4 - Güneş          | 0.0859        |
| 6    | K10 - Yaban hayvan  | 0.0773        |
| 7    | K14 - Sel riski     | 0.0699        |
| 8    | K7 - Rakım          | 0.0578        |
| 9    | K3 - Rüzgar         | 0.0500        |
| 10   | K13 - Hırsızlık     | 0.0418        |
| 11   | K12 - Rakip arıcı   | 0.0300        |
| 12   | K9 - Ağaç           | 0.0243        |
| 13   | K11 - Engebelilik   | 0.0183        |
| 14   | K6 - Komşu          | 0.0152        |

---

## Adım 4 — Tutarlılık Kontrolü

Karar vericinin verdiği karşılaştırma değerlerinin birbiriyle çelişip çelişmediği **Tutarlılık Oranı (CR)** ile ölçülür.

### Çelişki Örneği

- K2, K5'ten 2 kat önemli
- K5, K8'den 2 kat önemli

Bu durumda K2, K8'den **4 kat** önemli olmalıdır. Eğer K2-K8 karşılaştırmasına 7 verilirse tutarsızlık ortaya çıkar.

### Hesaplama

**λ_max (maksimum özdeğer):**

```
λ_max = mean( (A × w) / w )
```

**Tutarlılık İndeksi (CI):**

```
CI = (λ_max - n) / (n - 1)
```

**Rassal İndeks (RI):** Saaty'nin belirlediği tabloya göre n=14 için RI = 1.57

**Tutarlılık Oranı (CR):**

```
CR = CI / RI
```

### Kabul Kriteri

```
CR < 0.10  →  Tutarlı  ✓
CR ≥ 0.10  →  Tutarsız, karşılaştırmalar gözden geçirilmeli  ✗
```

### Bu Çalışmanın Tutarlılık Sonuçları

| Parametre | Değer |
|-----------|-------|
| λ_max     | 14.1606 |
| CI        | 0.0124  |
| RI        | 1.57    |
| **CR**    | **0.0079 ✓** |

CR = 0.0079 < 0.10 olduğundan ikili karşılaştırma matrisi **tutarlıdır.**

---

## Özet Akış

```
Karar Verici Öncelik Sırası
           ↓
   Yaklaşık Ağırlıklar
           ↓
  Ağırlık Oranları Hesapla
           ↓
Saaty Skalasına Yuvarla
           ↓
  14×14 Matris Oluştur
           ↓
 Sütun Normalize Et
           ↓
  Satır Ortalaması Al
           ↓
  Kriter Ağırlıkları (w)
           ↓
    CR Hesapla → CR < 0.10?
           ↓
       TUTARLI ✓
```
