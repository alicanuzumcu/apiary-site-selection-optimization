import numpy as np

# ─────────────────────────────────────────────
# KRİTERLER
# ─────────────────────────────────────────────
criteria = [
    "K1-Su",       "K2-Nektar",  "K3-Rüzgar",  "K4-Güneş",
    "K5-İlaç",     "K6-Komşu",   "K7-Rakım",   "K8-Ulaşım",
    "K9-Ağaç",     "K10-YabanH.","K11-Engebelilik","K12-RakipArıcı",
    "K13-Hırsızlık","K14-Sel"
]

# Kriter türü: 'benefit' → yüksek iyi, 'cost' → düşük iyi
crit_type = [
    "benefit",  # K1  Su
    "benefit",  # K2  Nektar
    "cost",     # K3  Rüzgar
    "benefit",  # K4  Güneş
    "cost",     # K5  İlaç riski
    "cost",     # K6  Komşu rahatsızlık
    "cost",     # K7  Rakım (yüksek rakım olumsuz)
    "benefit",  # K8  Ulaşım
    "benefit",  # K9  Ağaç
    "cost",     # K10 Yaban hayvan
    "cost",     # K11 Engebelilik
    "cost",     # K12 Rakip arıcı
    "cost",     # K13 Hırsızlık
    "cost",     # K14 Sel
]

# AHP'den gelen ağırlıklar
weights = np.array([
    0.0900,  # K1
    0.1655,  # K2
    0.0500,  # K3
    0.0859,  # K4
    0.1521,  # K5
    0.0152,  # K6
    0.0578,  # K7
    0.1218,  # K8
    0.0243,  # K9
    0.0773,  # K10
    0.0183,  # K11
    0.0300,  # K12
    0.0418,  # K13
    0.0699,  # K14
])

# ─────────────────────────────────────────────
# PERFORMANS MATRİSİ (Ham Puanlar 1-9)
# Yüksek puan her zaman "daha iyi" anlamına gelmiyor!
# cost kriterlerde yüksek puan = kötü durum
# ─────────────────────────────────────────────
#          K1  K2  K3  K4  K5  K6  K7  K8  K9  K10 K11 K12 K13 K14
raw = np.array([
    [6,  6,  4,  6,  3,  3,  5,  7,  5,  3,  3,  3,  4,  2],  # A - Dengeli köy
    [3,  5,  8,  7,  2,  2,  8,  2,  4,  6,  7,  2,  2,  2],  # B - Yüksek/rüzgarlı
    [7,  8,  3,  7,  9,  7,  3,  8,  3,  2,  2,  5,  6,  4],  # C - Tarım/ilaçlı
    [9,  7,  3,  5,  3,  4,  4,  6,  7,  5,  4,  4,  5,  9],  # D - Vadi/sel riskli
    [7,  9,  3,  8,  2,  3,  5,  7,  6,  3,  3,  8,  4,  2],  # E - İdeal/rakipli
], dtype=float)

locations = ["A - Dengeli Köy", "B - Yüksek/Rüzgarlı",
             "C - Tarım/İlaçlı", "D - Vadi/Sel Riskli", "E - İdeal/Rakipli"]

# ─────────────────────────────────────────────
# NORMALİZASYON
# benefit → x / max(x)
# cost    → min(x) / x
# ─────────────────────────────────────────────
norm = np.zeros_like(raw)
for j in range(raw.shape[1]):
    col = raw[:, j]
    if crit_type[j] == "benefit":
        norm[:, j] = col / col.max()
    else:
        norm[:, j] = col.min() / col

# ─────────────────────────────────────────────
# AĞIRLIKLI TOPLAM SKOR
# ─────────────────────────────────────────────
scores = norm @ weights

# ─────────────────────────────────────────────
# ÇIKTILAR
# ─────────────────────────────────────────────
print("=" * 60)
print("HAM PERFORMANS MATRİSİ (1-9 skalası)")
print("=" * 60)
header = f"{'':22}" + "".join(f"{c:>8}" for c in ["K1","K2","K3","K4","K5","K6","K7",
                                                     "K8","K9","K10","K11","K12","K13","K14"])
print(header)
for i, loc in enumerate(["A","B","C","D","E"]):
    row = f"  {loc} ({['Dengeli','Yüksek','Tarım','Vadi','İdeal'][i]}):      "
    row = f"  {loc}:                    "
    for val in raw[i]:
        row += f"{int(val):>8}"
    print(row)

print("\n" + "=" * 60)
print("NORMALİZE PERFORMANS MATRİSİ")
print("=" * 60)
print(header)
for i, loc in enumerate(["A","B","C","D","E"]):
    row = f"  {loc}:                    "
    for val in norm[i]:
        row += f"{val:>8.3f}"
    print(row)

print("\n" + "=" * 60)
print("AĞIRLIKLI TOPLAM SKORLAR")
print("=" * 60)
ranked = np.argsort(scores)[::-1]
for rank, idx in enumerate(ranked, 1):
    bar = "█" * int(scores[idx] * 50)
    print(f"  {rank}. Nokta {['A','B','C','D','E'][idx]} ({locations[idx]:25s})  "
          f"Skor: {scores[idx]:.4f}  {bar}")

best = ranked[0]
print(f"\n  ✓ En iyi lokasyon: Nokta {['A','B','C','D','E'][best]} — {locations[best]}")
print("=" * 60)