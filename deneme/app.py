import streamlit as st
import pandas as pd
import base64

from data import bitkiler, toprak, gubreler
from optimize import optimize_gubre

st.set_page_config(
    page_title="Bitki Optimizasyonu",
    layout="centered"
)

def get_base64(file):
    with open(file, "rb") as f:
        return base64.b64encode(f.read()).decode()

bg = get_base64("doga.jpg")

st.markdown(f"""
<style>

/* Streamlit üst bar tamamen kapalı */
header[data-testid="stHeader"],
div[data-testid="stToolbar"] {{
    display: none !important;
}}

.block-container {{
    padding-top: 1.5rem !important;
}}

/* Arka plan */
.stApp {{
    background-image: url("data:image/jpg;base64,{bg}");
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}}

/* Başlık */
.title {{
    text-align: center;
    font-size: 2.2rem;
    font-weight: 700;
    color: white;
    margin-bottom: 25px;
    text-shadow: 0 3px 10px rgba(0,0,0,0.7);
}}

/* Label */
.label {{
    color: white;
    font-weight: 600;
    font-size: 0.9rem;
    margin-top: 14px;
}}

/* Inputlar */
.stSelectbox > div > div,
.stNumberInput > div > div {{
    background: rgba(0,0,0,0.55);
    color: white;
    border-radius: 10px;
}}

.stSelectbox svg {{
    fill: white;
}}

.stRadio label p {{
    color: white;
}}

/* Buton */
.stButton button {{
    background: linear-gradient(135deg,#43a047,#2e7d32);
    color: white;
    font-weight: 700;
    border-radius: 12px;
    padding: 12px;
    margin-top: 18px;
}}

/* Sonuç alanı */
.result {{
    background: rgba(255,255,255,0.95);
    border-radius: 14px;
    padding: 18px;
    margin-top: 20px;
}}

hr {{
    display: none;
}}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="title"> Bitki Optimizasyonu</div>', unsafe_allow_html=True)

st.markdown('<div class="label">Bitki Seçimi</div>', unsafe_allow_html=True)
bitki_adi = st.selectbox("", bitkiler["bitki"], label_visibility="collapsed")


st.markdown('<div class="label">Toprak Değerleri</div>', unsafe_allow_html=True)
c1, c2, c3 = st.columns(3)

with c1:
    st.markdown("<div style='color:white; font-size:0.85rem; margin-bottom:4px;'>Azot (N)</div>", unsafe_allow_html=True)
    toprak_N = st.selectbox("N", ["Az", "Orta", "Yuksek"], label_visibility="collapsed")
with c2:
    st.markdown("<div style='color:white; font-size:0.85rem; margin-bottom:4px;'>Fosfor (P)</div>", unsafe_allow_html=True)
    toprak_P = st.selectbox("P", ["Az", "Orta", "Yuksek"], label_visibility="collapsed")
with c3:
    st.markdown("<div style='color:white; font-size:0.85rem; margin-bottom:4px;'>Potasyum (K)</div>", unsafe_allow_html=True)
    toprak_K = st.selectbox("K", ["Az", "Orta", "Yuksek"], label_visibility="collapsed")

st.markdown('<div class="label">Arazi Boyutu (dekar)</div>', unsafe_allow_html=True)
dekar = st.number_input(
    "",
    min_value=1.0,
    step=1.0,
    value=10.0,
    label_visibility="collapsed"
)

st.markdown('<div class="label">Optimizasyon Modu</div>', unsafe_allow_html=True)
oncelik = st.radio(
    "",
    ["Düşük Maliyet", "Yüksek Verim", "Minimum Toprak Zararı", "Dengeli"],
    horizontal=True,
    label_visibility="collapsed"
)

hesapla = st.button("Hesapla")

if hesapla:
    bitki = bitkiler[bitkiler["bitki"] == bitki_adi].iloc[0].copy()

    bitki["N_min"] = max(0, bitki["N_min"] - toprak["N"][toprak_N])
    bitki["N_max"] = max(0, bitki["N_max"] - toprak["N"][toprak_N])
    bitki["P_min"] = max(0, bitki["P_min"] - toprak["P"][toprak_P])
    bitki["P_max"] = max(0, bitki["P_max"] - toprak["P"][toprak_P])
    bitki["K_min"] = max(0, bitki["K_min"] - toprak["K"][toprak_K])
    bitki["K_max"] = max(0, bitki["K_max"] - toprak["K"][toprak_K])

    kod = {
        "Düşük Maliyet": "1",
        "Yüksek Verim": "2",
        "Minimum Toprak Zararı": "3",
        "Dengeli": "4"
    }[oncelik]

    sonuc = optimize_gubre(bitki, gubreler, kod)

    df = pd.DataFrame({
        "Gübre": gubreler["gubre"],
        "kg/da": sonuc.x.round(2)
    })
    
    df["Toplam (kg)"] = (df["kg/da"] * dekar).round(2)
    
    df["Birim Fiyat (TL/kg)"] = gubreler["maliyet"]
    
    df["Tutar (TL)"] = (df["Toplam (kg)"] * df["Birim Fiyat (TL/kg)"]).round(2)

    df = df[df["kg/da"] > 0].reset_index(drop=True)

    toplam_tutar = df["Tutar (TL)"].sum().round(2)

    st.subheader(" Optimum Gübre Miktarları")
    st.dataframe(df, use_container_width=True)
    
    st.markdown(
        f"<h3 style='text-align:right; color:#a5d6a7; text-shadow: 0 1px 2px rgba(0,0,0,0.8);'> Toplam Maliyet: {toplam_tutar} TL</h3>", 
        unsafe_allow_html=True
    )
    
    st.markdown('</div>', unsafe_allow_html=True)