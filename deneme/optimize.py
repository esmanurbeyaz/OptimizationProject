import numpy as np
from scipy.optimize import minimize

def optimize_gubre(bitki, gubreler, mod):

    N_oran = gubreler["N"].to_numpy()
    P_oran = gubreler["P"].to_numpy()
    K_oran = gubreler["K"].to_numpy()

    fiyat = gubreler["maliyet"].to_numpy()
    zarar = gubreler["zarar"].to_numpy()

    Nmin, Pmin, Kmin = bitki["N_min"], bitki["P_min"], bitki["K_min"]
    Nmax, Pmax, Kmax = bitki["N_max"], bitki["P_max"], bitki["K_max"]

    Nopt = (Nmin + Nmax) / 2
    Popt = (Pmin + Pmax) / 2
    Kopt = (Kmin + Kmax) / 2

    def calc_NPK(x):
        return (
            np.dot(x, N_oran),
            np.dot(x, P_oran),
            np.dot(x, K_oran),
        )

    #  Amaç Fonksiyonları 
    def obj_maliyet(x):
        return np.dot(x, fiyat)

    def obj_verim(x):
        N, P, K = calc_NPK(x)
        # Karesel hata (Sapma)
        return (N - Nopt)**2 + (P - Popt)**2 + (K - Kopt)**2

    def obj_toprak(x):
        return np.dot(x, zarar)

    # Mod Seçimi ve Ağırlıklandırma 
    if mod == "1": # Düşük Maliyet
        objective = obj_maliyet
        
    elif mod == "2": # Yüksek Verim
        objective = obj_verim
        
    elif mod == "3": # Minimum Toprak Zararı
        objective = obj_toprak
        
    else: # Dengeli Mod 
        objective = lambda x: (
            1.0 * obj_maliyet(x) +      
            20.0 * obj_toprak(x) +     
            150.0 * obj_verim(x)        
        )

    #  Kısıtlar 
    constraints = [
        {"type": "ineq", "fun": lambda x: np.dot(x, N_oran) - Nmin},
        {"type": "ineq", "fun": lambda x: np.dot(x, P_oran) - Pmin},
        {"type": "ineq", "fun": lambda x: np.dot(x, K_oran) - Kmin},

        {"type": "ineq", "fun": lambda x: Nmax - np.dot(x, N_oran)},
        {"type": "ineq", "fun": lambda x: Pmax - np.dot(x, P_oran)},
        {"type": "ineq", "fun": lambda x: Kmax - np.dot(x, K_oran)},
    ]

    # Sınırlar
    bounds = [
        (0, None),  # Üre
        (0, None),  # DAP
        (0, None),  # 15-15-15
        (0, None),  # Potasyum Sülfat
        (0, None)   # Organik Gübre
    ]

    x0 = np.ones(len(gubreler)) * 2

    return minimize(
        objective,
        x0,
        method="SLSQP",
        bounds=bounds,
        constraints=constraints
    )

# python -m streamlit run app.py
