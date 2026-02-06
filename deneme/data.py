import pandas as pd

# 1. Bitki ihtiyaç verileri
bitkiler = pd.DataFrame({
    "bitki": ["Mısır", "Buğday", "Patates", "Domates", "Ayçiçeği", "Pamuk"],
    "N_min": [20, 12, 16, 15, 8, 14],
    "N_max": [25, 16, 22, 20, 12, 18],
    "P_min": [8, 6, 8, 8, 6, 6],
    "P_max": [11, 9, 12, 12, 9, 9],
    "K_min": [10, 4, 15, 15, 8, 8],
    "K_max": [15, 8, 25, 25, 12, 12]
})

# 2. TOPRAK VERİLERİ
toprak = {
    "N": {"Az": 3, "Orta": 6, "Yuksek": 9},
    "P": {"Az": 2, "Orta": 5, "Yuksek": 8},
    "K": {"Az": 3, "Orta": 6, "Yuksek": 10}
}

# 3. GÜBRE VERİLERİ
gubreler = pd.DataFrame({
    "gubre": ["Ure", "DAP", "15-15-15", "PotasyumSulfat", "OrganikGubre"],

    # N-P-K Oranları 
    "N": [0.46, 0.18, 0.15, 0.00, 0.02],
    "P": [0.00, 0.46, 0.15, 0.00, 0.01],
    "K": [0.00, 0.00, 0.15, 0.50, 0.02],

    # Güncel Piyasa Fiyatları
    "maliyet": [16.0, 23.0, 18.0, 28.0, 4.0],

    # Toprak Zarar Katsayısı 
    "zarar": [8, 6, 5, 4, 1]
})