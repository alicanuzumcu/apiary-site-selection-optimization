import gurobipy as gp
from gurobipy import GRB
import numpy as np

# ─────────────────────────────────────────────
# VERİLER
# ─────────────────────────────────────────────
locations = ["A", "B", "C", "D", "E"]
n = len(locations)

# AHP'den gelen ağırlıklı skorlar
score = {
    "A": 0.7169,
    "B": 0.6219,
    "C": 0.7269,
    "D": 0.6777,
    "E": 0.8578
}

# Kapasite (max kovan)
capacity = {"A": 30, "B": 20, "C": 40, "D": 35, "E": 25}

# Kurulum maliyeti (TL)
fixed_cost = {"A": 800, "B": 1200, "C": 700, "D": 900, "E": 850}

# Parametreler
total_hives = 45   # toplam kovan
K = 2               # max seçilebilecek lokasyon sayısı
budget = 2500       # toplam kurulum bütçesi (TL)

# ─────────────────────────────────────────────
# MODEL
# ─────────────────────────────────────────────
m = gp.Model("AriKovani_Yerlestirme")
m.setParam("OutputFlag", 0)  # Gurobi logunu kapat

# Karar değişkenleri
y = m.addVars(locations, vtype=GRB.BINARY,   name="y")  # lokasyon seçimi
x = m.addVars(locations, vtype=GRB.INTEGER,  name="x")  # kovan sayısı

# Amaç fonksiyonu: ağırlıklı toplam skoru maksimize et
m.setObjective(gp.quicksum(score[i] * x[i] for i in locations), GRB.MAXIMIZE)

# ─────────────────────────────────────────────
# KISITLAR
# ─────────────────────────────────────────────

# K1: Toplam kovan sayısı = 100
m.addConstr(gp.quicksum(x[i] for i in locations) == total_hives, name="toplam_kovan")

# K2: Seçilmeyen lokasyona kovan atanamaz (kapasite bağlantısı)
for i in locations:
    m.addConstr(x[i] <= capacity[i] * y[i], name=f"kapasite_{i}")

# K3: En fazla K lokasyon seçilebilir
m.addConstr(gp.quicksum(y[i] for i in locations) <= K, name="max_lokasyon")

# K4: Toplam kurulum maliyeti bütçeyi aşamaz
m.addConstr(gp.quicksum(fixed_cost[i] * y[i] for i in locations) <= budget, name="butce")

# K5: x_i >= 0 (varsayılan, ama açık yazalım)
for i in locations:
    m.addConstr(x[i] >= 0, name=f"nonnegatif_{i}")

# ─────────────────────────────────────────────
# ÇÖZÜM
# ─────────────────────────────────────────────
m.optimize()

# ─────────────────────────────────────────────
# SONUÇLAR
# ─────────────────────────────────────────────
print("=" * 55)
print("MODEL: AHP Destekli 0-1 Tam Sayılı Programlama")
print("       Arı Kovanı Lokasyon ve Dağılım Optimizasyonu")
print("=" * 55)

if m.Status == GRB.OPTIMAL:
    print(f"\n  Çözüm Durumu : OPTİMAL")
    print(f"  Amaç Fonk. Z : {m.ObjVal:.4f}")
    print(f"  Toplam Kovan : {int(sum(x[i].X for i in locations))}")
    
    toplam_maliyet = sum(fixed_cost[i] * y[i].X for i in locations)
    print(f"  Kurulum Mal. : {toplam_maliyet:.0f} TL / {budget} TL bütçe")

    print("\n" + "─" * 55)
    print(f"  {'Lokasyon':<12} {'Seçildi?':<12} {'Kovan':<10} {'Skor':<10} {'Kapasite'}")
    print("─" * 55)
    for i in locations:
        sec = "✓ EVET" if y[i].X > 0.5 else "✗ HAYIR"
        kovan = int(x[i].X)
        dolu = f"{kovan}/{capacity[i]}"
        print(f"  {i:<12} {sec:<12} {kovan:<10} {score[i]:<10} {dolu}")
    
    print("─" * 55)
    secilen = [i for i in locations if y[i].X > 0.5]
    print(f"\n  Seçilen Lokasyonlar: {', '.join(secilen)}")
    print(f"  Toplam Z = ", end="")
    terms = " + ".join([f"{score[i]:.4f}×{int(x[i].X)}" for i in secilen])
    print(f"{terms} = {m.ObjVal:.4f}")

else:
    print(f"\n  Çözüm bulunamadı. Durum kodu: {m.Status}")

print("=" * 55)