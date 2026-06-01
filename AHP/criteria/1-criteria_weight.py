import numpy as np

# Kriterler (sıra: K1..K14)
criteria = ["K1-Su", "K2-Nektar", "K3-Rüzgar", "K4-Güneş", "K5-İlaç",
            "K6-Komşu", "K7-Rakım", "K8-Ulaşım", "K9-Ağaç",
            "K10-YabanH.", "K11-Engebelilik", "K12-RakipArıcı",
            "K13-Hırsızlık", "K14-Sel"]

# Kullanıcının öncelik sırasına göre yaklaşık ağırlıklar
# K2 > K5 > K8 > K1 > K4 > K10 > K14 > K7 > K3 > K13 > K12 > K9 > K11 > K6
approx_w = {
    "K1": 0.097,
    "K2": 0.175,
    "K3": 0.049,
    "K4": 0.087,
    "K5": 0.146,
    "K6": 0.015,
    "K7": 0.058,
    "K8": 0.117,
    "K9": 0.024,
    "K10": 0.078,
    "K11": 0.019,
    "K12": 0.029,
    "K13": 0.039,
    "K14": 0.068
}

keys = ["K1","K2","K3","K4","K5","K6","K7","K8","K9","K10","K11","K12","K13","K14"]
w = np.array([approx_w[k] for k in keys])
w = w / w.sum()  # normalize

n = len(w)

# Saaty skalasına yuvarlama fonksiyonu
def to_saaty(ratio):
    saaty = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    if ratio >= 1:
        for s in reversed(saaty):
            if ratio >= s - 0.5:
                return s
        return 1
    else:
        return 1 / to_saaty(1/ratio)

# Pairwise comparison matrisi oluştur
A = np.ones((n, n))
for i in range(n):
    for j in range(n):
        if i != j:
            ratio = w[i] / w[j]
            A[i][j] = to_saaty(ratio)

# Diagonal 1
np.fill_diagonal(A, 1.0)

# AHP hesaplamaları
# 1. Sütun normalizasyonu
col_sums = A.sum(axis=0)
A_norm = A / col_sums

# 2. Öncelik vektörü (satır ortalaması)
priority = A_norm.mean(axis=1)

# 3. Lambda max
Aw = A @ priority
lambda_max = (Aw / priority).mean()

# 4. Consistency Index
CI = (lambda_max - n) / (n - 1)

# 5. Random Index (Saaty tablosu)
RI_table = {1:0.00, 2:0.00, 3:0.58, 4:0.90, 5:1.12,
            6:1.24, 7:1.32, 8:1.41, 9:1.45, 10:1.49,
            11:1.51, 12:1.48, 13:1.56, 14:1.57, 15:1.59}
RI = RI_table[n]

# 6. Consistency Ratio
CR = CI / RI

print("=" * 55)
print("AHP SONUÇLARI")
print("=" * 55)
print(f"\nλ_max = {lambda_max:.4f}")
print(f"CI    = {CI:.4f}")
print(f"RI    = {RI:.2f}  (n={n})")
print(f"CR    = {CR:.4f}  {'✓ TUTARLI (< 0.10)' if CR < 0.10 else '✗ TUTARSIZ (> 0.10)'}")

print("\n" + "=" * 55)
print("KRİTER AĞIRLIKLARI")
print("=" * 55)
priority_order = np.argsort(priority)[::-1]
for rank, idx in enumerate(priority_order, 1):
    bar = "█" * int(priority[idx] * 100)
    print(f"  {rank:2}. {criteria[idx]:20s} w={priority[idx]:.4f}  {bar}")

print("\n" + "=" * 55)
print("İKİLİ KARŞILAŞTIRMA MATRİSİ (tam)")
print("=" * 55)
short = ["K1","K2","K3","K4","K5","K6","K7","K8","K9","K10","K11","K12","K13","K14"]
header = f"{'':>6}" + "".join(f"{s:>6}" for s in short)
print(header)
for i in range(n):
    row = f"{short[i]:>6}"
    for j in range(n):
        val = A[i][j]
        if val >= 1:
            row += f"{int(val):>6}"
        else:
            frac = f"1/{int(round(1/val))}"
            row += f"{frac:>6}"
    print(row)