# Arı Kovanı Lokasyon Optimizasyonu
### AHP Destekli 0-1 Tam Sayılı Programlama

Köy çevresindeki aday lokasyonlar arasından arı kovanları için en uygun yerleşim noktalarını seçen ve kovanları bu noktalara dağıtan bir karar destek modeli.

---

## İçindekiler

- [Proje Hakkında](#proje-hakkında)
- [Yöntem](#yöntem)
- [Kriterler](#kriterler)
- [Adım Adım İş Akışı](#adım-adım-iş-akışı)
- [Dosya Yapısı](#dosya-yapısı)
- [Gereksinimler](#gereksinimler)

---

## Proje Hakkında

Bu çalışma, arıcılıkta lokasyon seçimini sistematik bir çerçeveye oturtmayı amaçlamaktadır. Sezgisel tercihler yerine çok kriterli karar analizi ile optimizasyon tekniklerini bir arada kullanan iki aşamalı bir yaklaşım benimsenmiştir:

1. **AHP** ile kriterlerin göreceli önemi sayısallaştırılır ve her lokasyona bir performans skoru atanır.
2. **0-1 Tam Sayılı Programlama** ile bütçe, kapasite ve lokasyon sayısı gibi pratik kısıtlar altında toplam performansı maksimize eden atama gerçekleştirilir.

---

## Yöntem

### Aşama 1 — AHP (Analytic Hierarchy Process)

Analitik Hiyerarşi Süreci, birbiriyle çelişen kriterleri ikili karşılaştırmalar aracılığıyla ağırlıklandıran çok kriterli bir karar yöntemidir (Saaty, 1980).

- Kriterler, uzman öncelik sıralamasına göre yaklaşık ağırlıklar ile tanımlanır.
- Bu ağırlıklardan Saaty'nin 1–9 skalası kullanılarak ikili karşılaştırma matrisi ($A$) türetilir.
- Matris normalizasyonu ile öncelik vektörü ($\mathbf{w}^*$) hesaplanır.
- Tutarlılık Oranı ($CR < 0.10$) ile değerlendirmenin güvenilirliği sınanır.

### Aşama 2 — Performans Matrisi

Her aday lokasyon, 14 kriter üzerinden 1–9 skalasında puanlanır. Kriterler iki türe ayrılır:

- **Benefit (Fayda):** Yüksek puan daha iyi durumu ifade eder.
- **Cost (Maliyet):** Düşük puan daha iyi durumu ifade eder.

Normalizasyon dönüşümleri:

$$
\bar{r}_{ij} = \frac{r_{ij}}{\max_i r_{ij}} \quad \text{(benefit)}
\qquad
\bar{r}_{ij} = \frac{\min_i r_{ij}}{r_{ij}} \quad \text{(cost)}
$$

AHP ağırlıkları ile ağırlıklı toplam skor hesaplanır:

$$
s_i = \sum_{k=1}^{14} w_k^* \cdot \bar{r}_{ik}
$$

### Aşama 3 — 0-1 Tam Sayılı Programlama

#### Karar Değişkenleri

$$
y_i \in \{0, 1\} \quad \text{(lokasyon seçim değişkeni)}
\qquad
x_i \in \mathbb{Z}^+ \quad \text{(atanan kovan sayısı)}
$$

#### Amaç Fonksiyonu

$$
\max \; Z = \sum_{i \in I} s_i \cdot x_i
$$

#### Kısıtlar

| # | Açıklama | Formül |
|---|----------|--------|
| K1 | Toplam kovan dengesi | $\sum_{i} x_i = N$ |
| K2 | Kapasite–lokasyon bağlantısı | $x_i \leq cap_i \cdot y_i \quad \forall i$ |
| K3 | Maksimum lokasyon sayısı | $\sum_{i} y_i \leq K$ |
| K4 | Bütçe kısıtı | $\sum_{i} f_i \cdot y_i \leq B$ |
| K5 | Negatif olmama | $x_i \geq 0 \quad \forall i$ |

Model, **Gurobi** ile çözülmektedir.

---

## Kriterler

Lokasyon değerlendirmesinde kullanılan 14 kriter ve türleri:

| Kod | Kriter | Tür |
|-----|--------|-----|
| K1 | Su kaynağına yakınlık | Benefit |
| K2 | Nektar kaynağı zenginliği | Benefit |
| K3 | Rüzgar durumu | Cost |
| K4 | Güneşlenme süresi | Benefit |
| K5 | İlaçlama riski | Cost |
| K6 | Komşuluk rahatsızlığı | Cost |
| K7 | Rakım | Cost |
| K8 | Ulaşılabilirlik | Benefit |
| K9 | Ağaç / gölge varlığı | Benefit |
| K10 | Yabani hayvan tehlikesi | Cost |
| K11 | Engebelilik | Cost |
| K12 | Rakip arıcı varlığı | Cost |
| K13 | Hırsızlık riski | Cost |
| K14 | Sel / taşkın riski | Cost |

Uzman öncelik sıralaması: **K2 > K5 > K8 > K1 > K4 > K10 > K14 > K7 > K3 > K13 > K12 > K9 > K11 > K6**

---

## Adım Adım İş Akışı

```
1. ahp_kriter_agirliklari.ipynb
   │
   ├── Kriter öncelik sıralaması tanımlanır
   ├── Yaklaşık ağırlıklardan ikili karşılaştırma matrisi (A) oluşturulur
   ├── Sütun normalizasyonu → öncelik vektörü (w*) hesaplanır
   ├── λ_max, CI ve CR hesaplanır
   └── CR < 0.10 → tutarlılık onaylanır, w* bir sonraki adıma aktarılır
   
2. performans_matrisi.ipynb
   │
   ├── Her lokasyon 14 kriter için 1-9 skalasında puanlanır (ham matris R)
   ├── Benefit/cost türüne göre normalizasyon uygulanır (normalize matris R̄)
   ├── Ağırlıklı toplam skor hesaplanır: s_i = R̄ · w*
   └── Lokasyon skorları (s_i) bir sonraki adıma aktarılır

3. ari_kovani_optimizasyon.ipynb
   │
   ├── s_i skorları amaç fonksiyonu katsayısı olarak yüklenir
   ├── Karar değişkenleri (y_i, x_i) tanımlanır
   ├── Kısıtlar (K1–K5) modele eklenir
   ├── Gurobi ile model çözülür
   └── Seçilen lokasyonlar ve kovan dağılımı raporlanır
```


---
