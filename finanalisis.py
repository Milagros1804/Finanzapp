import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from datetime import date
import json, io, os, math

st.set_page_config(
    page_title="Finanálisis",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ══════════════════════════════════════════
# CSS — NEON BRUTALIST
# ══════════════════════════════════════════
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700;800&family=Inter:wght@500;600;700;800;900&display=swap');

*, html, body, [class*="css"] {
    font-family: 'Space Grotesk', sans-serif !important;
}
.stApp { background-color: #060606 !important; }
.block-container { padding: 0 !important; max-width: 100% !important; }
#MainMenu, footer, header { visibility: hidden; }
[data-testid="stSidebar"] { display: none; }

::-webkit-scrollbar { width: 5px; height: 5px; }
::-webkit-scrollbar-track { background: #0A0A0A; }
::-webkit-scrollbar-thumb { background: #222; border-radius: 10px; }

.topnav {
    background: #060606;
    border-bottom: 2px solid #141414;
    padding: 0 44px; height: 64px;
    display: flex; align-items: center; justify-content: space-between;
    position: sticky; top: 0; z-index: 999;
}
.nav-logo {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 22px; font-weight: 800; letter-spacing: -0.03em;
}
.nav-logo .y { color: #EEFF00; }
.nav-logo .r { color: #FF3366; }
.nav-logo .w { color: #F1F5F9; }
.nav-links { display: flex; gap: 8px; align-items: center; }
.nav-pill {
    font-size: 11px; font-weight: 800; padding: 7px 16px; border-radius: 8px;
    background: #111; border: 1.5px solid #1E1E1E; color: #555;
    letter-spacing: 0.07em; text-transform: uppercase;
}

.hero {
    background: #0A0A0A;
    border-bottom: 2px solid #111;
    padding: 56px 52px;
}
.hero-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 52px;
    align-items: center;
}
.hero-img-wrap {
    position: relative;
    border-radius: 16px;
    overflow: hidden;
    border: 2px solid #1A1A1A;
    border-left: 3px solid #FF3366;
    aspect-ratio: 4 / 3;
    background: #0F0F0F;
    box-shadow: 0 24px 64px rgba(0,0,0,0.7), 0 0 0 1px rgba(255,51,102,0.1);
}
.hero-img-wrap img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
    filter: brightness(0.92) contrast(1.05);
}
.hero-img-badge {
    position: absolute;
    bottom: 14px; left: 14px; right: 14px;
    background: rgba(6,6,6,0.88);
    border: 1.5px solid #1A1A1A;
    border-radius: 8px;
    padding: 10px 14px;
    backdrop-filter: blur(10px);
    display: flex;
    align-items: center;
    justify-content: space-between;
}
.hib-title { font-size: 12px; font-weight: 800; color: #E2E8F0; }
.hib-sub   { font-size: 11px; font-weight: 600; color: #444; }
.hib-dot   { width: 8px; height: 8px; border-radius: 50%; background: #00FFCC; flex-shrink: 0; }
.live-tag {
    display: inline-flex; align-items: center; gap: 9px;
    border: 1.5px solid #1E1E1E; border-radius: 8px;
    padding: 7px 15px; margin-bottom: 28px; background: #0F0F0F;
}
.live-dot {
    width: 8px; height: 8px; border-radius: 50%; background: #EEFF00;
    animation: blink 1.5s infinite; flex-shrink: 0;
}
@keyframes blink { 0%,100%{opacity:1} 50%{opacity:0.15} }
.live-tag span {
    font-size: 12px; font-weight: 700; color: #555;
    letter-spacing: 0.08em; text-transform: uppercase;
}
.hero-h1 {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 62px; font-weight: 800;
    line-height: 0.93; letter-spacing: -0.05em; margin-bottom: 22px;
}
.hero-h1 .hw { color: #E2E8F0; display: block; }
.hero-h1 .hy { color: #EEFF00; display: block; }
.hero-h1 .hr { color: #FF3366; display: block; }
.hero-sub {
    font-size: 17px; font-weight: 600; color: #666;
    max-width: 480px; line-height: 1.65;
}
.hero-sub strong { color: #EEFF00; font-weight: 800; }

.cards-row {
    display: grid; grid-template-columns: repeat(3,1fr);
    gap: 3px; background: #111;
}
.nb-card {
    background: #0A0A0A; padding: 32px 26px;
    position: relative; overflow: hidden;
    transition: background 0.2s;
    border-bottom: 3px solid transparent;
}
.nb-card:hover { background: #0F0F0F; }
.nbc-r { border-bottom-color: #FF3366; }
.nbc-y { border-bottom-color: #EEFF00; }
.nbc-g { border-bottom-color: #00FFCC; }

.bg-num {
    position: absolute; top: -8px; right: 8px;
    font-size: 120px; font-weight: 900; line-height: 1;
    user-select: none; pointer-events: none;
    font-family: 'Space Grotesk', sans-serif;
}
.bgn-r { color: #FF3366; opacity: 0.08; }
.bgn-y { color: #EEFF00; opacity: 0.07; }
.bgn-g { color: #00FFCC; opacity: 0.07; }

.num-badge {
    display: inline-flex; align-items: center; justify-content: center;
    width: 42px; height: 42px; border-radius: 10px;
    font-size: 18px; font-weight: 900; margin-bottom: 18px;
    font-family: 'Space Grotesk', sans-serif;
}
.nb-br { background: rgba(255,51,102,0.15); color: #FF3366; border: 2px solid rgba(255,51,102,0.3); }
.nb-by { background: rgba(238,255,0,0.1);  color: #CCDD00; border: 2px solid rgba(238,255,0,0.25); }
.nb-bg { background: rgba(0,255,204,0.1);  color: #00CCAA; border: 2px solid rgba(0,255,204,0.2); }

.card-title {
    font-size: 22px; font-weight: 800; color: #F1F5F9;
    margin-bottom: 12px; line-height: 1.2; letter-spacing: -0.02em;
}
.card-desc {
    font-size: 15px; font-weight: 700; color: #BEBEBE;
    line-height: 1.65; margin-bottom: 22px;
}
.card-chips { display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 20px; }
.chip {
    font-size: 11px; font-weight: 800; padding: 5px 12px;
    border-radius: 6px; text-transform: uppercase; letter-spacing: 0.06em;
}
.ch-r { background: rgba(255,51,102,0.12); color: #FF3366; border: 1px solid rgba(255,51,102,0.25); }
.ch-y { background: rgba(238,255,0,0.1);  color: #CCDD00; border: 1px solid rgba(238,255,0,0.22); }
.ch-g { background: rgba(0,255,204,0.1);  color: #00CCAA; border: 1px solid rgba(0,255,204,0.2); }
.card-cta { display: inline-flex; align-items: center; gap: 10px; font-size: 14px; font-weight: 800; }
.cta-arr {
    width: 32px; height: 32px; border-radius: 50%;
    display: flex; align-items: center; justify-content: center; font-size: 15px;
}
.arr-r { background: rgba(255,51,102,0.15); color: #FF3366; }
.arr-y { background: rgba(238,255,0,0.12);  color: #CCDD00; }
.arr-g { background: rgba(0,255,204,0.1);   color: #00CCAA; }

.footer-strip {
    display: grid; grid-template-columns: repeat(3,1fr);
    gap: 3px; background: #111;
}
.feat-box { background: #0A0A0A; padding: 22px 24px; border-top: 3px solid; }
.fb-r { border-top-color: #FF3366; }
.fb-y { border-top-color: #EEFF00; }
.fb-g { border-top-color: #00FFCC; }
.feat-title { font-size: 15px; font-weight: 800; color: #E2E8F0; margin-bottom: 6px; }
.feat-desc  { font-size: 13px; font-weight: 600; color: #666; line-height: 1.55; }

.page-wrap { padding: 0 44px 64px; }
.page-eyebrow {
    font-size: 11px; font-weight: 800; letter-spacing: 0.14em;
    text-transform: uppercase; margin-bottom: 10px; display: block;
}
.page-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 36px; font-weight: 800; color: #F1F5F9;
    letter-spacing: -0.03em; margin-bottom: 8px; line-height: 1.1;
}
.page-sub { font-size: 15px; font-weight: 600; color: #666; }

.alert {
    border-radius: 10px; padding: 14px 18px; margin: 10px 0;
    font-size: 14px; font-weight: 700; line-height: 1.5;
}
.a-green  { background: rgba(0,255,204,0.08);  border: 1.5px solid rgba(0,255,204,0.25);  color: #00CCAA; }
.a-yellow { background: rgba(251,191,36,0.1);  border: 1.5px solid rgba(251,191,36,0.3);  color: #FBBF24; }
.a-red    { background: rgba(255,51,102,0.1);  border: 1.5px solid rgba(255,51,102,0.3);  color: #FF3366; }

.sem { border-radius: 10px; padding: 13px 16px; margin: 12px 0; font-size: 14px; font-weight: 800; }
.sem-g { background: rgba(0,255,204,0.08);  border: 1.5px solid rgba(0,255,204,0.25);  color: #00CCAA; }
.sem-y { background: rgba(251,191,36,0.1);  border: 1.5px solid rgba(251,191,36,0.3);  color: #FBBF24; }
.sem-r { background: rgba(255,51,102,0.1);  border: 1.5px solid rgba(255,51,102,0.3);  color: #FF3366; }

.kpi-box {
    background: #111; border: 1.5px solid #1A1A1A; border-radius: 10px; padding: 14px 16px;
}
.kpi-lbl { font-size: 10px; font-weight: 800; color: #444; text-transform: uppercase; letter-spacing: 0.1em; margin-bottom: 5px; }
.kpi-val { font-size: 22px; font-weight: 900; color: #F1F5F9; line-height: 1.1; }

.tcea-panel {
    background: #111; border: 1.5px solid #1E1E1E; border-radius: 12px;
    padding: 20px; margin: 16px 0; border-top: 3px solid #FF3366;
}
.tcea-title {
    font-size: 12px; font-weight: 800; color: #FF3366;
    text-transform: uppercase; letter-spacing: 0.12em; margin-bottom: 16px;
    display: flex; align-items: center; gap: 8px;
}
.new-tag {
    background: rgba(238,255,0,0.1); border: 1px solid rgba(238,255,0,0.2);
    color: #CCDD00; font-size: 9px; padding: 2px 7px; border-radius: 4px;
    font-weight: 800; letter-spacing: 0.06em;
}
.tcea-row {
    display: flex; justify-content: space-between; align-items: center;
    padding: 9px 0; border-bottom: 1px solid #161616;
}
.tcea-row:last-child { border-bottom: none; }
.tcea-lbl { font-size: 13px; font-weight: 600; color: #777; }
.tcea-val { font-size: 14px; font-weight: 800; }
.tcea-result {
    background: rgba(255,51,102,0.08); border: 1.5px solid rgba(255,51,102,0.25);
    border-radius: 8px; padding: 12px 16px; margin-top: 12px;
    display: flex; justify-content: space-between; align-items: center;
}
.tcea-res-lbl { font-size: 13px; font-weight: 800; color: #FF3366; }
.tcea-res-val { font-size: 24px; font-weight: 900; color: #FF3366; line-height: 1; }
.tcea-note { font-size: 12px; font-weight: 700; color: #444; margin-top: 10px; line-height: 1.5; }

.sec-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 14px; font-weight: 800; color: #333;
    text-transform: uppercase; letter-spacing: 0.12em;
    padding: 24px 0 14px; display: flex; align-items: center; gap: 12px;
}
.sec-title::after { content:''; flex:1; height:1px; background:#141414; }

.tx-card {
    background: #0A0A0A; border: 1.5px solid #141414; border-radius: 10px;
    padding: 14px 18px; margin-bottom: 6px;
    display: flex; align-items: center; justify-content: space-between;
    transition: border-color 0.2s;
}
.tx-card:hover { border-color: #222; }
.tx-name { font-size: 15px; font-weight: 800; color: #F1F5F9; margin-bottom: 3px; }
.tx-meta { font-size: 12px; font-weight: 600; color: #444; }
.tx-cat {
    display: inline-block; font-size: 10px; font-weight: 800;
    padding: 2px 8px; border-radius: 4px; background: #141414; color: #555;
    margin-left: 7px; text-transform: uppercase; letter-spacing: 0.05em;
}
.tx-in  { font-size: 18px; font-weight: 900; color: #00FFCC; }
.tx-out { font-size: 18px; font-weight: 900; color: #FF3366; }

.prog-wrap { background: #1A1A1A; border-radius: 6px; height: 7px; overflow: hidden; margin-top: 8px; }
.prog-fill { height: 7px; border-radius: 6px; }

.info-box {
    background: #0F0F0F; border: 2px solid #EEFF00; border-radius: 12px;
    padding: 20px 24px; margin-top: 20px;
}
.info-box-title { font-size: 15px; font-weight: 900; color: #EEFF00; margin-bottom: 8px; }
.info-box-desc  { font-size: 14px; font-weight: 600; color: #777; line-height: 1.6; }
.info-box-desc strong { color: #E2E8F0; font-weight: 800; }

.hr-dark { border: none; border-top: 2px solid #111; margin: 22px 0; }

div[data-testid="metric-container"] {
    background: #111 !important; border: 1.5px solid #1A1A1A !important;
    border-radius: 10px !important; padding: 18px 16px !important;
}
div[data-testid="metric-container"] label {
    color: #444 !important; font-size: 10px !important; font-weight: 800 !important;
    text-transform: uppercase !important; letter-spacing: 0.1em !important;
    font-family: 'Space Grotesk', sans-serif !important;
}
div[data-testid="metric-container"] [data-testid="stMetricValue"] {
    color: #F1F5F9 !important; font-size: 22px !important; font-weight: 900 !important;
    font-family: 'Space Grotesk', sans-serif !important;
}
div[data-testid="metric-container"] [data-testid="stMetricDelta"] {
    font-size: 12px !important; font-weight: 700 !important;
}
.stNumberInput input, .stTextInput input, .stTextArea textarea {
    background: #111 !important; border: 1.5px solid #1E1E1E !important;
    border-radius: 10px !important; color: #F1F5F9 !important;
    font-size: 15px !important; font-weight: 700 !important;
    font-family: 'Space Grotesk', sans-serif !important;
}
.stSelectbox > div > div {
    background: #111 !important; border: 1.5px solid #1E1E1E !important;
    border-radius: 10px !important; color: #F1F5F9 !important;
    font-size: 14px !important; font-weight: 700 !important;
}
.stDateInput input {
    background: #111 !important; border: 1.5px solid #1E1E1E !important;
    color: #F1F5F9 !important; border-radius: 10px !important;
    font-size: 14px !important; font-weight: 700 !important;
}
label, .stNumberInput label, .stTextInput label,
.stSelectbox label, .stTextArea label, .stDateInput label,
.stSlider label, .stRadio > label {
    color: #555 !important; font-size: 11px !important; font-weight: 800 !important;
    text-transform: uppercase !important; letter-spacing: 0.09em !important;
    font-family: 'Space Grotesk', sans-serif !important;
}
.stRadio label {
    color: #AAAAAA !important; font-size: 14px !important;
    font-weight: 700 !important; text-transform: none !important; letter-spacing: 0 !important;
}
.stButton > button {
    background: #FF3366 !important; color: #FFFFFF !important;
    border: none !important; border-radius: 10px !important;
    font-family: 'Space Grotesk', sans-serif !important;
    font-size: 14px !important; font-weight: 900 !important;
    letter-spacing: 0.04em !important; padding: 10px 20px !important;
    transition: all 0.2s !important;
}
.stButton > button:hover {
    background: #FF1A4F !important;
    box-shadow: 0 4px 20px rgba(255,51,102,0.4) !important;
    transform: translateY(-1px) !important;
}
[data-testid="stTabs"] [data-baseweb="tab-list"] {
    background: #0A0A0A !important; border-radius: 10px !important;
    padding: 4px !important; gap: 3px !important; border: 1.5px solid #141414 !important;
}
[data-testid="stTabs"] [data-baseweb="tab"] {
    background: transparent !important; color: #444 !important;
    border-radius: 8px !important; font-size: 13px !important;
    font-weight: 800 !important; padding: 9px 18px !important;
    letter-spacing: 0.03em !important;
    font-family: 'Space Grotesk', sans-serif !important;
}
[data-testid="stTabs"] [aria-selected="true"] {
    background: #FF3366 !important; color: #FFFFFF !important;
}
[data-testid="stDataFrame"] * {
    color: #E2E8F0 !important; font-family: 'Space Grotesk', sans-serif !important;
    font-size: 13px !important;
}
h1, h2, h3, h4 { color: #F1F5F9 !important; font-family: 'Space Grotesk', sans-serif !important; }
p { color: #888 !important; font-weight: 600 !important; }
hr { border-color: #141414 !important; }
div[data-baseweb="select"] { background: transparent !important; }
.stExpander {
    background: #0A0A0A !important; border: 1.5px solid #141414 !important;
    border-radius: 10px !important;
}
</style>
""", unsafe_allow_html=True)


# ══════════════════════════════════════════
# CONSTANTES
# ══════════════════════════════════════════
MONEDAS      = {"S/ Soles": "S/", "$ Dolares": "$", "EUR Euros": "EUR"}
CAT_GASTOS   = ["Alimentacion","Vivienda","Transporte","Salud",
                "Educacion","Ropa","Entretenimiento","Servicios",
                "Tecnologia","Regalos","Deporte","Otros"]
CAT_INGRESOS = ["Sueldo","Freelance","Inversiones","Regalo",
                "Negocio","Beca","Bono","Otros"]
ICON_CAT = {
    "Alimentacion":"🍔","Vivienda":"🏠","Transporte":"🚗","Salud":"💊",
    "Educacion":"📚","Ropa":"👗","Entretenimiento":"🎮","Servicios":"💡",
    "Tecnologia":"📱","Regalos":"🎁","Deporte":"🏋️","Otros":"📦",
    "Sueldo":"💼","Freelance":"💰","Inversiones":"📈","Regalo":"🎁",
    "Negocio":"🏪","Beca":"📚","Bono":"💳",
}
COLOR_CAT = {
    "Alimentacion":"#F87171","Vivienda":"#FB923C","Transporte":"#FBBF24",
    "Salud":"#34D399","Educacion":"#60A5FA","Ropa":"#F472B6",
    "Entretenimiento":"#A78BFA","Servicios":"#94A3B8","Tecnologia":"#22D3EE",
    "Regalos":"#FB7185","Deporte":"#4ADE80","Otros":"#94A3B8",
    "Sueldo":"#EEFF00","Freelance":"#34D399","Inversiones":"#FBBF24",
    "Negocio":"#60A5FA","Beca":"#A78BFA","Bono":"#F472B6"
}

LP = dict(
    paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color="#888", family="Space Grotesk", size=12),
    xaxis=dict(gridcolor="#141414", linecolor="#1A1A1A",
               tickfont=dict(color="#555", size=11)),
    yaxis=dict(gridcolor="#141414", linecolor="#1A1A1A",
               tickfont=dict(color="#555", size=11)),
    legend=dict(font=dict(color="#888", size=12), bgcolor="rgba(0,0,0,0)"),
    margin=dict(t=50, b=30, l=10, r=10),
)


# ══════════════════════════════════════════
# SESSION STATE — privado por sesion
# ══════════════════════════════════════════
def _init():
    defaults = {
        "pagina":      "inicio",
        "txs":         [],
        "moneda_fin":  "S/ Soles",
        "moneda_pres": "S/ Soles",
        "moneda_comp": "S/ Soles",
        "meta_ahorro": 0.0,
        "editando":    None,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

_init()


# ══════════════════════════════════════════
# HELPERS
# ══════════════════════════════════════════
def ir_a(p):
    st.session_state.pagina = p
    st.rerun()

def sym(key="moneda_fin"):
    return MONEDAS.get(st.session_state[key], "S/")

def fmt(n, key="moneda_fin"):
    return f"{sym(key)} {n:,.2f}"

def total_i(lst=None):
    lst = lst if lst is not None else st.session_state.txs
    return sum(x["monto"] for x in lst if x["tipo"] == "Ingreso")

def total_g(lst=None):
    lst = lst if lst is not None else st.session_state.txs
    return sum(x["monto"] for x in lst if x["tipo"] == "Gasto")

def balance(lst=None):
    return total_i(lst) - total_g(lst)

def pct_ahorro(lst=None):
    ti = total_i(lst)
    return round(balance(lst) / ti * 100, 1) if ti > 0 else 0.0

def cat_label(c):
    ico = ICON_CAT.get(c, "📦")
    return f"{ico} {c}"


# ══════════════════════════════════════════
# CALCULOS FINANCIEROS
# ══════════════════════════════════════════
def cuota_francesa(monto, tna_pct, meses):
    tm = tna_pct / 100.0 / 12.0
    if tm == 0 or meses == 0:
        return monto / meses if meses > 0 else 0.0
    return monto * tm * (1 + tm) ** meses / ((1 + tm) ** meses - 1)

def tna_a_tea(tna_pct):
    tm = tna_pct / 100.0 / 12.0
    return ((1 + tm) ** 12 - 1) * 100.0

def calcular_tcea(monto, tna_pct, meses, seguro_mes=0.0, comision_mes=0.0):
    """TCEA via Newton-Raphson sobre el flujo de caja real."""
    cuota = cuota_francesa(monto, tna_pct, meses)
    pago_mes = cuota + seguro_mes + comision_mes
    if pago_mes <= 0 or meses <= 0:
        return round(tna_a_tea(tna_pct), 2)
    # semilla = tasa mensual nominal
    tm = max(tna_pct / 100.0 / 12.0, 1e-6)
    for _ in range(300):
        try:
            f  = -monto + sum(pago_mes / (1 + tm) ** t for t in range(1, meses + 1))
            fp = sum(-t * pago_mes / (1 + tm) ** (t + 1) for t in range(1, meses + 1))
            if abs(fp) < 1e-15:
                break
            tm_new = tm - f / fp
            if tm_new <= -1:
                tm_new = 1e-6
            if abs(tm_new - tm) < 1e-12:
                tm = tm_new
                break
            tm = tm_new
        except (OverflowError, ZeroDivisionError):
            break
    tcea = ((1 + tm) ** 12 - 1) * 100.0
    return round(max(tcea, tna_a_tea(tna_pct)), 2)

def tabla_amortizacion(monto, tna_pct, meses):
    tm    = tna_pct / 100.0 / 12.0
    cuota = cuota_francesa(monto, tna_pct, meses)
    saldo = monto
    rows  = []
    for i in range(1, meses + 1):
        interes = saldo * tm
        capital = cuota - interes
        saldo   = max(saldo - capital, 0.0)
        rows.append({
            "Mes": i,
            "Cuota": round(cuota, 2),
            "Capital": round(capital, 2),
            "Interes": round(interes, 2),
            "Saldo restante": round(saldo, 2),
        })
    return pd.DataFrame(rows)

def semaforo_tcea(tcea):
    if tcea <= 15:
        return "sem-g", "🟢 TCEA BAJA — Buena oportunidad, el costo real es bajo"
    elif tcea <= 30:
        return "sem-y", "🟡 TCEA MEDIA — Evalua bien todos los costos antes de firmar"
    else:
        return "sem-r", "🔴 TCEA ALTA — Cuidado, el costo real total es muy elevado"


# ══════════════════════════════════════════
# COMPONENTES REUTILIZABLES
# ══════════════════════════════════════════
def topnav():
    st.markdown("""
    <div class="topnav">
        <div class="nav-logo">
            <span class="y">Fin</span><span class="r">an</span><span class="w">álisis</span>
        </div>
        <div class="nav-links">
            <span class="nav-pill">🏦 Prestamos</span>
            <span class="nav-pill">⚖️ Comparador</span>
            <span class="nav-pill">📊 Finanzas</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

def selector_moneda(key_state, label="💱 Moneda"):
    opciones = list(MONEDAS.keys())
    idx = opciones.index(st.session_state[key_state]) \
          if st.session_state[key_state] in opciones else 0
    sel = st.radio(label, opciones, index=idx,
                   horizontal=True, key=f"radio_{key_state}")
    if sel != st.session_state[key_state]:
        st.session_state[key_state] = sel
        st.rerun()
    return MONEDAS[st.session_state[key_state]]


# ══════════════════════════════════════════════════════════
# PAGINA: INICIO
# ══════════════════════════════════════════════════════════
if st.session_state.pagina == "inicio":
    topnav()

    # ── Cargar imagen hero ──────────────────────────────────
    import base64, pathlib
    hero_img_b64 = ""
    for _ext in ["png", "jpg", "jpeg", "webp"]:
        _p = pathlib.Path(f"hero.{_ext}")
        if _p.exists():
            with open(_p, "rb") as _f:
                hero_img_b64 = base64.b64encode(_f.read()).decode()
            _mime = "image/png" if _ext == "png" else "image/jpeg"
            break

    if hero_img_b64:
        _img_html = (
            '<div class="hero-img-wrap">'
            '<img src="data:' + _mime + ';base64,' + hero_img_b64 + '" alt="Finanalisis">'
            '<div class="hero-img-badge">'
            '<div>'
            '<div class="hib-title">Finan&#225;lisis</div>'
            '<div class="hib-sub">Decisiones con datos reales</div>'
            '</div>'
            '<div class="hib-dot"></div>'
            '</div>'
            '</div>'
        )
    else:
        _img_html = """
        <div class="hero-img-wrap" style="display:flex;align-items:center;justify-content:center;">
            <div style="text-align:center;">
                <div style="font-size:56px;margin-bottom:12px;">📊</div>
                <div style="font-size:13px;font-weight:800;color:#222;text-transform:uppercase;letter-spacing:0.1em;">
                    Coloca hero.png<br>en la misma carpeta
                </div>
            </div>
        </div>"""

    st.markdown(f"""
    <div class="hero">
        <div class="hero-grid">
            <div>
                <div class="live-tag">
                    <div class="live-dot"></div>
                    <span>Decide con datos, no con suposiciones</span>
                </div>
                <h1 class="hero-h1">
                    <span class="hw">Conoce el</span>
                    <span class="hy">costo real</span>
                    <span class="hr">de tu dinero</span>
                </h1>
                <p class="hero-sub">
                    No te dejes enganar por la TNA. Calcula la <strong>TCEA real</strong>,
                    compara bancos y controla cada sol que ganas o gastas.
                </p>
            </div>
            {_img_html}
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div style="padding:0 40px;">', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3, gap="small")

    with c1:
        st.markdown("""
        <div class="nb-card nbc-r" style="border-radius:12px;">
            <div class="bg-num bgn-r">01</div>
            <div class="num-badge nb-br">01</div>
            <div class="card-title">Calculadora de Prestamos</div>
            <div class="card-desc">
                Descubre tu cuota mensual exacta, la TEA y la TCEA real
                incluyendo seguros y comisiones. Semaforo de riesgo automatico.
            </div>
            <div class="card-chips">
                <span class="chip ch-r">TEA / TCEA</span>
                <span class="chip ch-r">Amortizacion</span>
                <span class="chip ch-r">Semaforo</span>
            </div>
            <div class="card-cta" style="color:#FF3366;">
                <div class="cta-arr arr-r">&#8594;</div>
                Calcular ahora
            </div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Abrir Calculadora", key="b1", use_container_width=True):
            ir_a("prestamos")

    with c2:
        st.markdown("""
        <div class="nb-card nbc-y" style="border-radius:12px;">
            <div class="bg-num bgn-y">02</div>
            <div class="num-badge nb-by">02</div>
            <div class="card-title">Comparador de Bancos</div>
            <div class="card-desc">
                Compara hasta 3 bancos por TCEA real, no solo por tasa nominal.
                Descubre cual te cobra menos incluyendo todos los costos ocultos.
            </div>
            <div class="card-chips">
                <span class="chip ch-y">Hasta 3 bancos</span>
                <span class="chip ch-y">TCEA real</span>
                <span class="chip ch-y">Ranking</span>
            </div>
            <div class="card-cta" style="color:#CCDD00;">
                <div class="cta-arr arr-y">&#8594;</div>
                Comparar ahora
            </div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Abrir Comparador", key="b2", use_container_width=True):
            ir_a("comparador")

    with c3:
        st.markdown("""
        <div class="nb-card nbc-g" style="border-radius:12px;">
            <div class="bg-num bgn-g">03</div>
            <div class="num-badge nb-bg">03</div>
            <div class="card-title">Gestor de Finanzas</div>
            <div class="card-desc">
                Registra tus ingresos y gastos, define metas de ahorro y
                recibe alertas calculadas sobre tus ingresos reales.
            </div>
            <div class="card-chips">
                <span class="chip ch-g">Alertas reales</span>
                <span class="chip ch-g">Meta de ahorro</span>
                <span class="chip ch-g">Exportar Excel</span>
            </div>
            <div class="card-cta" style="color:#00CCAA;">
                <div class="cta-arr arr-g">&#8594;</div>
                Gestionar ahora
            </div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Abrir Gestor de Finanzas", key="b3", use_container_width=True):
            ir_a("finanzas")

    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="footer-strip" style="margin:3px 40px 0;border-radius:0 0 12px 12px;">
        <div class="feat-box fb-r">
            <div class="feat-title">🚦 TEA + TCEA reales</div>
            <div class="feat-desc">
                El costo total del credito con seguros y comisiones incluidos.
                Sabe exactamente cuanto pagas.
            </div>
        </div>
        <div class="feat-box fb-y">
            <div class="feat-title">💱 S/ · $ · EUR por seccion</div>
            <div class="feat-desc">
                Elige la moneda en cada herramienta de forma independiente.
                Sin confusion de simbolos.
            </div>
        </div>
        <div class="feat-box fb-g">
            <div class="feat-title">✅ Alertas correctas</div>
            <div class="feat-desc">
                El porcentaje de gasto se calcula sobre tus ingresos totales,
                no sobre el total de gastos.
            </div>
        </div>
    </div>
    <div style="height:48px;"></div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════
# PAGINA: CALCULADORA DE PRESTAMOS
# ══════════════════════════════════════════════════════════
elif st.session_state.pagina == "prestamos":
    topnav()
    st.markdown('<div class="page-wrap">', unsafe_allow_html=True)

    if st.button("← Volver al inicio", key="back1"):
        ir_a("inicio")

    st.markdown("""
    <div style="padding:32px 0 24px;">
        <span class="page-eyebrow" style="color:#FF3366;">01 · Calculadora</span>
        <div class="page-title">🏦 Calculadora de Prestamos</div>
        <div class="page-sub">
            Ingresa los datos del prestamo y descubre el costo real antes de firmar
        </div>
    </div>
    """, unsafe_allow_html=True)

    s = selector_moneda("moneda_pres")

    col1, col2 = st.columns([1, 2], gap="large")

    with col1:
        monto = st.number_input(
            f"Monto del prestamo ({s})",
            min_value=100.0, max_value=10_000_000.0,
            value=10_000.0, step=500.0, format="%.2f"
        )
        tna = st.number_input(
            "Tasa Nominal Anual — TNA (%)",
            min_value=0.1, max_value=200.0,
            value=18.0, step=0.5, format="%.2f"
        )
        meses = st.slider("Plazo en meses", min_value=3, max_value=360, value=24, step=3)

        st.markdown('<div class="hr-dark"></div>', unsafe_allow_html=True)
        st.markdown(
            '<p style="font-size:13px;font-weight:800;color:#555;'
            'text-transform:uppercase;letter-spacing:0.08em;">'
            'Costos adicionales (opcional)</p>',
            unsafe_allow_html=True
        )
        seguro   = st.number_input(
            f"Seguro desgravamen por mes ({s})",
            min_value=0.0, value=0.0, step=1.0, format="%.2f"
        )
        comision = st.number_input(
            f"Comisiones y gastos por mes ({s})",
            min_value=0.0, value=0.0, step=1.0, format="%.2f"
        )

        # ── Calculos
        cuota      = cuota_francesa(monto, tna, meses)
        total_pago = cuota * meses
        int_total  = total_pago - monto
        tea        = tna_a_tea(tna)
        tcea       = calcular_tcea(monto, tna, meses, seguro, comision)
        pago_real  = cuota + seguro + comision

        csem, msem = semaforo_tcea(tcea)
        st.markdown(f'<div class="sem {csem}">{msem}</div>', unsafe_allow_html=True)

        st.markdown('<div class="hr-dark"></div>', unsafe_allow_html=True)

        k1, k2 = st.columns(2)
        k1.metric("Cuota mensual",     f"{s} {cuota:,.2f}")
        k2.metric("Total a pagar",     f"{s} {total_pago:,.2f}")
        k1.metric("Intereses totales", f"{s} {int_total:,.2f}")
        k2.metric("Costo del credito", f"{int_total / monto * 100:.1f}%")

        # ── Panel TEA / TCEA
        if (seguro + comision) > 0:
            nota_tcea = (
                f"La TNA de {tna:.1f}% en realidad te cuesta {tcea:.1f}% anual "
                f"por los cargos adicionales."
            )
        else:
            nota_tcea = (
                "Ingresa seguros o comisiones arriba para ver la TCEA real del banco."
            )

        st.markdown(f"""
        <div class="tcea-panel">
            <div class="tcea-title">
                TEA / TCEA Real <span class="new-tag">CLAVE</span>
            </div>
            <div class="tcea-row">
                <span class="tcea-lbl">Tasa Nominal Anual (TNA)</span>
                <span class="tcea-val" style="color:#FBBF24;">{tna:.2f}%</span>
            </div>
            <div class="tcea-row">
                <span class="tcea-lbl">TEA (Tasa Efectiva Anual)</span>
                <span class="tcea-val" style="color:#A855F7;">{tea:.2f}%</span>
            </div>
            <div class="tcea-row">
                <span class="tcea-lbl">Cuota base mensual</span>
                <span class="tcea-val" style="color:#888;">{s} {cuota:,.2f}</span>
            </div>
            <div class="tcea-row">
                <span class="tcea-lbl">+ Seguro desgravamen/mes</span>
                <span class="tcea-val" style="color:#888;">{s} {seguro:,.2f}</span>
            </div>
            <div class="tcea-row">
                <span class="tcea-lbl">+ Comisiones y gastos/mes</span>
                <span class="tcea-val" style="color:#888;">{s} {comision:,.2f}</span>
            </div>
            <div class="tcea-row">
                <span class="tcea-lbl" style="font-weight:800;color:#E2E8F0;">
                    Pago real mensual
                </span>
                <span class="tcea-val" style="color:#E2E8F0;">{s} {pago_real:,.2f}</span>
            </div>
            <div class="tcea-result">
                <span class="tcea-res-lbl">TCEA — Costo Real Total</span>
                <span class="tcea-res-val">{tcea:.2f}%</span>
            </div>
            <div class="tcea-note">⚠️ {nota_tcea}</div>
        </div>
        """, unsafe_allow_html=True)

        # Datos rapidos
        st.markdown(f"""
        <div style="background:#111;border:1.5px solid #1A1A1A;border-radius:10px;
                    padding:16px 18px;margin-top:12px;">
            <div style="font-size:11px;font-weight:800;color:#333;
                         text-transform:uppercase;letter-spacing:0.1em;margin-bottom:12px;">
                Datos rapidos
            </div>
            <div style="display:flex;justify-content:space-between;margin-bottom:8px;">
                <span style="font-size:13px;font-weight:600;color:#666;">Cuota diaria equiv.</span>
                <span style="font-size:13px;font-weight:800;color:#E2E8F0;">{s} {cuota / 30:,.2f}</span>
            </div>
            <div style="display:flex;justify-content:space-between;margin-bottom:8px;">
                <span style="font-size:13px;font-weight:600;color:#666;">Tasa mensual (TM)</span>
                <span style="font-size:13px;font-weight:800;color:#E2E8F0;">{tna / 12:.3f}%</span>
            </div>
            <div style="display:flex;justify-content:space-between;">
                <span style="font-size:13px;font-weight:600;color:#666;">Duracion</span>
                <span style="font-size:13px;font-weight:800;color:#E2E8F0;">
                    {meses // 12} anio(s) {meses % 12} mes(es)
                </span>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        df = tabla_amortizacion(monto, tna, meses)

        # Donut capital vs intereses
        fig_d = go.Figure(go.Pie(
            values=[round(monto, 2), round(int_total, 2)],
            labels=["Capital", "Intereses"],
            hole=0.65,
            marker=dict(colors=["#A855F7", "#FF3366"],
                        line=dict(color="#060606", width=3)),
            textinfo="label+percent",
            textfont=dict(color="#F1F5F9", size=12, family="Space Grotesk"),
        ))
        fig_d.update_layout(
            title=dict(
                text="Composicion del prestamo",
                font=dict(color="#E2E8F0", size=14, family="Space Grotesk")
            ),
            annotations=[dict(
                text=f"<b>{s} {total_pago:,.0f}</b>",
                x=0.5, y=0.5, font_size=16,
                font_color="#F1F5F9", font_family="Space Grotesk",
                showarrow=False
            )],
            height=300, **LP
        )
        st.plotly_chart(fig_d, use_container_width=True)

        # Barras capital vs interes
        fig_b = go.Figure()
        fig_b.add_trace(go.Bar(
            x=df["Mes"], y=df["Capital"],
            name="Capital", marker_color="#A855F7", opacity=0.9
        ))
        fig_b.add_trace(go.Bar(
            x=df["Mes"], y=df["Interes"],
            name="Interes", marker_color="#FF3366", opacity=0.9
        ))
        fig_b.update_layout(
            title=dict(
                text="Capital vs Interes por mes",
                font=dict(color="#E2E8F0", size=14, family="Space Grotesk")
            ),
            barmode="stack", height=280, **LP
        )
        st.plotly_chart(fig_b, use_container_width=True)

    # Tabla amortizacion
    st.markdown('<div class="sec-title">Tabla de Amortizacion Completa</div>',
                unsafe_allow_html=True)
    df_show = df.copy()
    for c in ["Cuota", "Capital", "Interes", "Saldo restante"]:
        df_show[c] = df_show[c].apply(lambda x: f"{s} {x:,.2f}")
    st.dataframe(df_show, use_container_width=True, height=320, hide_index=True)

    st.markdown('</div>', unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════
# PAGINA: COMPARADOR DE BANCOS
# ══════════════════════════════════════════════════════════
elif st.session_state.pagina == "comparador":
    topnav()
    st.markdown('<div class="page-wrap">', unsafe_allow_html=True)

    if st.button("← Volver al inicio", key="back2"):
        ir_a("inicio")

    st.markdown("""
    <div style="padding:32px 0 24px;">
        <span class="page-eyebrow" style="color:#CCDD00;">02 · Comparador</span>
        <div class="page-title">⚖️ Comparador de Bancos</div>
        <div class="page-sub">
            Compara hasta 3 bancos por TCEA real — no solo por tasa nominal
        </div>
    </div>
    """, unsafe_allow_html=True)

    sc = selector_moneda("moneda_comp")

    ca, cb = st.columns(2, gap="large")
    with ca:
        monto_c = st.number_input(
            f"Monto a solicitar ({sc})",
            min_value=100.0, max_value=10_000_000.0,
            value=10_000.0, step=500.0, format="%.2f"
        )
    with cb:
        meses_c = st.slider("Plazo en meses", min_value=3, max_value=360, value=24, step=3)

    st.markdown('<div class="sec-title">Datos de cada entidad financiera</div>',
                unsafe_allow_html=True)

    BORDERS = ["#FF3366", "#EEFF00", "#00FFCC"]
    TEXTS   = ["#FF3366", "#CCDD00", "#00CCAA"]
    DEFS    = [("Banco A", 18.0), ("Banco B", 24.0), ("Banco C", 12.0)]
    bancos  = []
    cols    = st.columns(3, gap="large")

    for i, col in enumerate(cols):
        with col:
            bc = BORDERS[i]
            tc = TEXTS[i]
            st.markdown(f"""
            <div style="background:#0A0A0A;border:1.5px solid #141414;
                        border-top:3px solid {bc};border-radius:12px;
                        padding:14px 16px 4px;margin-bottom:10px;">
                <div style="font-size:12px;font-weight:800;color:{tc};
                             letter-spacing:0.1em;text-transform:uppercase;">
                    Banco {i + 1}
                </div>
            </div>
            """, unsafe_allow_html=True)
            nom   = st.text_input("Nombre",          DEFS[i][0], key=f"cn{i}")
            tna_b = st.number_input("TNA (%)",        0.1, 200.0, DEFS[i][1], 0.5,
                                    key=f"ct{i}", format="%.2f")
            seg_b = st.number_input(f"Seguro/mes ({sc})", 0.0, 100_000.0, 0.0, 1.0,
                                    key=f"cs{i}", format="%.2f")
            com_b = st.number_input(f"Comision/mes ({sc})", 0.0, 100_000.0, 0.0, 1.0,
                                    key=f"cc{i}", format="%.2f")

            cuota_b = cuota_francesa(monto_c, tna_b, meses_c)
            tea_b   = tna_a_tea(tna_b)
            tcea_b  = calcular_tcea(monto_c, tna_b, meses_c, seg_b, com_b)
            pago_b  = cuota_b + seg_b + com_b

            csem, msem = semaforo_tcea(tcea_b)
            st.markdown(
                f'<div class="sem {csem}" style="font-size:12px;">{msem}</div>',
                unsafe_allow_html=True
            )
            st.markdown(f"""
            <div style="display:grid;grid-template-columns:1fr 1fr;gap:6px;margin-top:8px;">
                <div class="kpi-box">
                    <div class="kpi-lbl">TNA</div>
                    <div class="kpi-val" style="font-size:16px;color:#FBBF24;">{tna_b:.1f}%</div>
                </div>
                <div class="kpi-box">
                    <div class="kpi-lbl">TEA</div>
                    <div class="kpi-val" style="font-size:16px;color:#A855F7;">{tea_b:.1f}%</div>
                </div>
                <div class="kpi-box" style="grid-column:span 2;border-top:2px solid {bc};">
                    <div class="kpi-lbl">TCEA Real</div>
                    <div class="kpi-val" style="color:{tc};font-size:22px;">{tcea_b:.2f}%</div>
                </div>
                <div class="kpi-box">
                    <div class="kpi-lbl">Cuota/mes</div>
                    <div class="kpi-val" style="font-size:14px;">{sc} {cuota_b:,.2f}</div>
                </div>
                <div class="kpi-box">
                    <div class="kpi-lbl">Pago real/mes</div>
                    <div class="kpi-val" style="font-size:14px;">{sc} {pago_b:,.2f}</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

            bancos.append({
                "nombre": nom, "tna": tna_b, "tea": tea_b, "tcea": tcea_b,
                "cuota": cuota_b, "pago_real": pago_b,
                "total_real": pago_b * meses_c,
                "color": bc, "color_t": tc,
            })

    st.markdown('<hr class="hr-dark">', unsafe_allow_html=True)

    mejor = min(bancos, key=lambda x: x["tcea"])
    peor  = max(bancos, key=lambda x: x["tcea"])
    diff_tcea   = peor["tcea"] - mejor["tcea"]
    diff_monto  = peor["total_real"] - mejor["total_real"]

    st.markdown(f"""
    <div style="background:rgba(0,255,204,0.07);border:1.5px solid rgba(0,255,204,0.25);
                border-radius:10px;padding:16px 20px;margin-bottom:20px;">
        <div style="font-size:15px;font-weight:900;color:#00CCAA;margin-bottom:4px;">
            Mejor opcion: <span style="color:#F1F5F9;">{mejor['nombre']}</span>
        </div>
        <div style="font-size:13px;font-weight:700;color:#666;">
            TCEA {mejor['tcea']:.2f}% vs {peor['tcea']:.2f}% del mas caro —
            Diferencia de <strong style="color:#00FFCC;">{diff_tcea:.1f} puntos</strong> ·
            Ahorro total aprox. <strong style="color:#00FFCC;">{sc} {diff_monto:,.2f}</strong>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Grafico comparativo
    fig = make_subplots(
        rows=1, cols=3,
        subplot_titles=["TCEA Real (%)", "Pago real/mes", "Total pagado"],
        horizontal_spacing=0.10
    )
    for b in bancos:
        kw = dict(marker_color=b["color"], showlegend=True)
        fig.add_trace(
            go.Bar(name=b["nombre"], x=[b["nombre"]], y=[b["tcea"]],
                   text=[f"{b['tcea']:.1f}%"], textposition="outside",
                   textfont=dict(color=b["color_t"], size=12,
                                 family="Space Grotesk"), **kw),
            row=1, col=1
        )
        kw["showlegend"] = False
        fig.add_trace(
            go.Bar(name=b["nombre"], x=[b["nombre"]], y=[b["pago_real"]],
                   text=[f"{sc} {b['pago_real']:,.0f}"], textposition="outside",
                   textfont=dict(color=b["color_t"], size=11,
                                 family="Space Grotesk"), **kw),
            row=1, col=2
        )
        fig.add_trace(
            go.Bar(name=b["nombre"], x=[b["nombre"]], y=[b["total_real"]],
                   text=[f"{sc} {b['total_real']:,.0f}"], textposition="outside",
                   textfont=dict(color=b["color_t"], size=11,
                                 family="Space Grotesk"), **kw),
            row=1, col=3
        )
    fig.update_layout(
        title=dict(
            text="Comparacion visual — TCEA · Pago real · Total",
            font=dict(color="#E2E8F0", size=15, family="Space Grotesk")
        ),
        height=380, barmode="group",
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#888", family="Space Grotesk"),
        legend=dict(font=dict(color="#888"), bgcolor="rgba(0,0,0,0)"),
        margin=dict(t=60, b=40, l=10, r=10),
    )
    fig.update_xaxes(gridcolor="#141414", linecolor="#1A1A1A")
    fig.update_yaxes(gridcolor="#141414", linecolor="#1A1A1A")
    st.plotly_chart(fig, use_container_width=True)

    # Tabla resumen
    st.markdown('<div class="sec-title">Tabla comparativa completa</div>',
                unsafe_allow_html=True)
    rows_comp = []
    for b in bancos:
        rows_comp.append({
            "Banco":                   b["nombre"],
            "TNA":                     f"{b['tna']:.2f}%",
            "TEA":                     f"{b['tea']:.2f}%",
            "TCEA Real":               f"{b['tcea']:.2f}%",
            f"Cuota base ({sc})":      f"{b['cuota']:,.2f}",
            f"Pago real/mes ({sc})":   f"{b['pago_real']:,.2f}",
            f"Total pagado ({sc})":    f"{b['total_real']:,.2f}",
            "vs mejor (TCEA)":         ("MEJOR" if b["nombre"] == mejor["nombre"]
                                        else f"+{b['tcea'] - mejor['tcea']:.2f}%"),
        })
    st.dataframe(pd.DataFrame(rows_comp), use_container_width=True, hide_index=True)

    st.markdown('</div>', unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════
# PAGINA: GESTOR DE FINANZAS
# ══════════════════════════════════════════════════════════
elif st.session_state.pagina == "finanzas":
    topnav()
    st.markdown('<div class="page-wrap">', unsafe_allow_html=True)

    if st.button("← Volver al inicio", key="back3"):
        ir_a("inicio")

    b_val   = balance()
    b_color = "#00FFCC" if b_val >= 0 else "#FF3366"

    st.markdown(f"""
    <div style="padding:32px 0 20px;display:flex;align-items:flex-start;
                justify-content:space-between;flex-wrap:wrap;gap:16px;">
        <div>
            <span class="page-eyebrow" style="color:#00FFCC;">03 · Finanzas Personales</span>
            <div class="page-title">📊 Gestor de Finanzas</div>
            <div class="page-sub">
                Registra movimientos, analiza y alcanza tus metas de ahorro
            </div>
        </div>
        <div style="text-align:right;padding-top:32px;">
            <div style="font-size:11px;font-weight:800;text-transform:uppercase;
                        letter-spacing:0.1em;color:#333;margin-bottom:4px;">Balance total</div>
            <div style="font-family:'Space Grotesk',sans-serif;font-size:34px;
                        font-weight:900;color:{b_color};letter-spacing:-0.03em;">
                {fmt(b_val)}
            </div>
            <div style="font-size:12px;font-weight:600;color:#444;">
                {date.today().strftime("%d/%m/%Y")} &middot; {len(st.session_state.txs)} movimientos
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── ALERTAS — % sobre ingresos, umbral 30%
    ti_tot = total_i()
    tg_tot = total_g()

    if ti_tot > 0 and tg_tot > 0:
        cat_g = {}
        for tx in st.session_state.txs:
            if tx["tipo"] == "Gasto":
                cat_g[tx["categoria"]] = cat_g.get(tx["categoria"], 0) + tx["monto"]
        for cat, val in cat_g.items():
            pct_i = val / ti_tot * 100
            if pct_i >= 30:
                lbl = cat_label(cat)
                st.markdown(
                    f'<div class="alert a-yellow">⚠️ <b>{lbl}</b> representa el '
                    f'<b>{pct_i:.1f}% de tus ingresos</b> ({fmt(val)}) — '
                    f'Considera reducirlo.</div>',
                    unsafe_allow_html=True
                )
    elif ti_tot == 0 and tg_tot > 0:
        st.markdown(
            '<div class="alert a-red">🚨 Tienes gastos pero sin ingresos registrados. '
            'Registra tus ingresos para ver el analisis.</div>',
            unsafe_allow_html=True
        )

    # Meta de ahorro
    if st.session_state.meta_ahorro > 0:
        ahorrado = balance()
        pct_meta = min(100.0,
                       round(ahorrado / st.session_state.meta_ahorro * 100, 1)
                       ) if ahorrado > 0 else 0.0
        c_meta = ("a-green" if pct_meta >= 100
                  else "a-yellow" if pct_meta >= 50
                  else "a-red")
        emoji = "🎯✅" if pct_meta >= 100 else "🎯"
        st.markdown(f"""
        <div class="alert {c_meta}">
            {emoji} <b>Meta de ahorro: {fmt(st.session_state.meta_ahorro)}</b>
            — Llevas {fmt(max(0.0, ahorrado))} ({pct_meta}%)
            <div class="prog-wrap" style="margin-top:8px;">
                <div class="prog-fill"
                     style="width:{pct_meta}%;
                            background:{'#00FFCC' if pct_meta >= 100 else '#EEFF00'};"></div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    # Configuracion
    with st.expander("⚙️ Configuracion — Moneda / Meta"):
        ec1, ec2, ec3 = st.columns(3)
        with ec1:
            opciones_m = list(MONEDAS.keys())
            idx_m = opciones_m.index(st.session_state.moneda_fin) \
                    if st.session_state.moneda_fin in opciones_m else 0
            mon_sel = st.selectbox("Moneda", opciones_m, index=idx_m)
            if mon_sel != st.session_state.moneda_fin:
                st.session_state.moneda_fin = mon_sel
                st.rerun()
        with ec2:
            meta_input = st.number_input(
                f"Meta de ahorro ({sym()})",
                min_value=0.0,
                value=float(st.session_state.meta_ahorro),
                step=100.0, format="%.2f"
            )
            if abs(meta_input - st.session_state.meta_ahorro) > 0.001:
                st.session_state.meta_ahorro = meta_input
        with ec3:
            st.markdown("""
            <div style="background:#111;border:1.5px solid #1A1A1A;border-radius:10px;
                        padding:16px;text-align:center;margin-top:22px;">
                <div style="font-size:13px;font-weight:700;color:#555;line-height:1.6;">
                    Tus datos son <strong style="color:#EEFF00;">privados</strong>.<br>
                    Cada usuario ve solo sus propios movimientos.
                </div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('<hr class="hr-dark">', unsafe_allow_html=True)

    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Ingresos",  fmt(total_i()))
    k2.metric("Gastos",    fmt(total_g()))
    k3.metric("Balance",   fmt(balance()))
    k4.metric("% Ahorro",  f"{pct_ahorro()}%")

    st.markdown('<hr class="hr-dark">', unsafe_allow_html=True)

    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "➕ Registrar", "📋 Movimientos", "📊 Analisis", "📅 Por Mes", "📥 Exportar"
    ])

    # ── TAB 1: REGISTRAR ─────────────────────────────────
    with tab1:
        editando = st.session_state.editando
        if editando is not None:
            tx_ed = st.session_state.txs[editando]
            st.markdown(
                f'<div class="sec-title">Editando movimiento #{editando + 1}</div>',
                unsafe_allow_html=True
            )
        else:
            st.markdown('<div class="sec-title">Nuevo Movimiento</div>',
                        unsafe_allow_html=True)

        tipo_def = 0 if (editando is None or tx_ed["tipo"] == "Ingreso") else 1
        tipo = st.radio(
            "Tipo de movimiento",
            ["💚 Ingreso", "🔴 Gasto"],
            horizontal=True, index=tipo_def
        )
        es_i = "Ingreso" in tipo

        r1, r2 = st.columns(2, gap="large")
        with r1:
            desc_def  = tx_ed["descripcion"] if editando is not None else ""
            monto_def = tx_ed["monto"]        if editando is not None else 0.0
            fecha_def = (date.fromisoformat(tx_ed["fecha"])
                         if editando is not None else date.today())
            descripcion = st.text_input(
                "Descripcion",
                value=desc_def,
                placeholder="Ej: Sueldo mensual, Almuerzo..."
            )
            monto_tx = st.number_input(
                f"Monto ({sym()})",
                min_value=0.0, value=float(monto_def),
                step=0.5, format="%.2f"
            )
            fecha_tx = st.date_input("Fecha", value=fecha_def)

        with r2:
            cats    = CAT_INGRESOS if es_i else CAT_GASTOS
            cat_idx = 0
            if editando is not None and tx_ed["categoria"] in cats:
                cat_idx = cats.index(tx_ed["categoria"])
            categoria = st.selectbox("Categoria", cats, index=cat_idx)
            nota_def  = tx_ed.get("nota", "") if editando is not None else ""
            nota = st.text_area(
                "Nota (opcional)", value=nota_def,
                placeholder="Detalle adicional...", height=80
            )
            c_prev  = "#00FFCC" if es_i else "#FF3366"
            bg_prev = "rgba(0,255,204,0.07)" if es_i else "rgba(255,51,102,0.07)"
            brd_pr  = "rgba(0,255,204,0.25)" if es_i else "rgba(255,51,102,0.25)"
            signo   = "+" if es_i else "−"
            st.markdown(f"""
            <div style="background:{bg_prev};border:2px solid {brd_pr};
                        border-radius:12px;padding:24px;text-align:center;margin-top:4px;">
                <div style="font-family:'Space Grotesk',sans-serif;font-size:2.6rem;
                            font-weight:900;color:{c_prev};letter-spacing:-0.03em;">
                    {signo}{sym()} {monto_tx:,.2f}
                </div>
                <div style="font-size:11px;font-weight:800;letter-spacing:0.15em;
                            text-transform:uppercase;color:{c_prev};opacity:0.6;margin-top:8px;">
                    {'INGRESO' if es_i else 'GASTO'}
                </div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        bb1, bb2 = st.columns(2)
        with bb1:
            lbl_btn = ("💾 Actualizar movimiento" if editando is not None
                       else "💾 Guardar movimiento")
            if st.button(lbl_btn, use_container_width=True):
                if not descripcion.strip():
                    st.warning("⚠️ Escribe una descripcion")
                elif monto_tx <= 0:
                    st.warning("⚠️ El monto debe ser mayor a 0")
                else:
                    nuevo = {
                        "tipo":        "Ingreso" if es_i else "Gasto",
                        "descripcion": descripcion.strip(),
                        "monto":       round(monto_tx, 2),
                        "categoria":   categoria,
                        "fecha":       str(fecha_tx),
                        "nota":        nota.strip(),
                        "moneda":      sym(),
                    }
                    if editando is not None:
                        st.session_state.txs[editando] = nuevo
                        st.session_state.editando = None
                        st.success("✅ Movimiento actualizado")
                    else:
                        st.session_state.txs.append(nuevo)
                        st.success(
                            f"✅ {'Ingreso' if es_i else 'Gasto'} de "
                            f"{fmt(monto_tx)} registrado"
                        )
                        if es_i:
                            st.balloons()
                    st.rerun()
        with bb2:
            lbl_can = ("❌ Cancelar edicion" if editando is not None else "🗑️ Limpiar")
            if st.button(lbl_can, use_container_width=True):
                st.session_state.editando = None
                st.rerun()

    # ── TAB 2: MOVIMIENTOS ─────────────────────────────────
    with tab2:
        st.markdown('<div class="sec-title">Historial de Movimientos</div>',
                    unsafe_allow_html=True)
        if not st.session_state.txs:
            st.markdown("""
            <div style="text-align:center;padding:60px 20px;">
                <div style="font-size:4rem;">💸</div>
                <div style="font-family:'Space Grotesk',sans-serif;font-size:1.5rem;
                            color:#F1F5F9;margin-top:14px;font-weight:900;">
                    Sin movimientos aun
                </div>
                <div style="font-size:15px;font-weight:700;color:#555;margin-top:8px;">
                    Ve a <b style="color:#EEFF00;">Registrar</b> para agregar
                    tu primer movimiento
                </div>
            </div>
            """, unsafe_allow_html=True)
        else:
            f1, f2, f3, f4 = st.columns(4)
            f_tipo = f1.selectbox("Tipo",       ["Todos", "Ingreso", "Gasto"])
            todas_cats = sorted(set(x["categoria"] for x in st.session_state.txs))
            f_cat  = f2.selectbox("Categoria",  ["Todas"] + todas_cats)
            f_bus  = f3.text_input("Buscar",    placeholder="Descripcion...")
            meses_d = sorted(
                set(x["fecha"][:7] for x in st.session_state.txs), reverse=True
            )
            f_mes  = f4.selectbox("Mes",        ["Todos"] + meses_d)

            filtrado = list(enumerate(st.session_state.txs))
            if f_tipo != "Todos":
                filtrado = [(i, x) for i, x in filtrado if x["tipo"] == f_tipo]
            if f_cat != "Todas":
                filtrado = [(i, x) for i, x in filtrado if x["categoria"] == f_cat]
            if f_bus:
                filtrado = [(i, x) for i, x in filtrado
                            if f_bus.lower() in x["descripcion"].lower()]
            if f_mes != "Todos":
                filtrado = [(i, x) for i, x in filtrado
                            if x["fecha"].startswith(f_mes)]
            filtrado = sorted(filtrado, key=lambda ix: ix[1]["fecha"], reverse=True)

            tx_filt = [x for _, x in filtrado]
            mk1, mk2, mk3 = st.columns(3)
            mk1.metric("Ingresos", fmt(total_i(tx_filt)))
            mk2.metric("Gastos",   fmt(total_g(tx_filt)))
            mk3.metric("Balance",  fmt(balance(tx_filt)))

            st.markdown(
                f'<p style="color:#444;font-size:13px;font-weight:700;margin:10px 0 14px;">'
                f'{len(filtrado)} movimiento(s)</p>',
                unsafe_allow_html=True
            )

            for idx_orig, tx in filtrado:
                es_ii  = tx["tipo"] == "Ingreso"
                nota_t = f" · {tx['nota']}" if tx.get("nota") else ""
                sgn    = "+" if es_ii else "−"
                cl     = "tx-in" if es_ii else "tx-out"
                ico    = "💚" if es_ii else "🔴"
                lbl_c  = cat_label(tx["categoria"])

                col_c, col_e, col_d = st.columns([6, 0.5, 0.5])
                with col_c:
                    st.markdown(f"""
                    <div class="tx-card">
                        <div>
                            <div class="tx-name">
                                {ico} {tx['descripcion']}
                                <span class="tx-cat">{lbl_c}</span>
                            </div>
                            <div class="tx-meta">📅 {tx['fecha']}{nota_t}</div>
                        </div>
                        <div class="{cl}">
                            {sgn}{tx['moneda']} {tx['monto']:,.2f}
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
                with col_e:
                    if st.button("✏️", key=f"edit_{idx_orig}"):
                        st.session_state.editando = idx_orig
                        st.rerun()
                with col_d:
                    if st.button("🗑️", key=f"del_{idx_orig}"):
                        st.session_state.txs.pop(idx_orig)
                        if st.session_state.editando == idx_orig:
                            st.session_state.editando = None
                        st.rerun()

    # ── TAB 3: ANALISIS ────────────────────────────────────
    with tab3:
        st.markdown('<div class="sec-title">Analisis de Finanzas</div>',
                    unsafe_allow_html=True)
        if not st.session_state.txs:
            st.info("Registra movimientos para ver el analisis")
        else:
            g1, g2 = st.columns(2)
            with g1:
                ti_a = total_i()
                tg_a = total_g()
                if ti_a + tg_a > 0:
                    fig1 = go.Figure(go.Pie(
                        labels=["Ingresos", "Gastos"],
                        values=[ti_a, tg_a],
                        hole=0.62,
                        marker=dict(colors=["#EEFF00", "#FF3366"],
                                    line=dict(color="#060606", width=3)),
                        textfont=dict(size=12, family="Space Grotesk"),
                    ))
                    fig1.update_layout(
                        title=dict(
                            text="Ingresos vs Gastos",
                            font=dict(color="#E2E8F0", size=14,
                                      family="Space Grotesk")
                        ),
                        height=300,
                        annotations=[dict(
                            text=f"<b>{fmt(ti_a - tg_a)}</b>",
                            x=0.5, y=0.5,
                            font=dict(size=12, color="#F1F5F9",
                                      family="Space Grotesk"),
                            showarrow=False
                        )],
                        **LP
                    )
                    st.plotly_chart(fig1, use_container_width=True)

            with g2:
                g_cat = {}
                for tx in st.session_state.txs:
                    if tx["tipo"] == "Gasto":
                        g_cat[tx["categoria"]] = \
                            g_cat.get(tx["categoria"], 0) + tx["monto"]
                if g_cat:
                    cs = sorted(g_cat, key=g_cat.get, reverse=True)
                    fig2 = go.Figure(go.Bar(
                        y=[cat_label(c)[:22] for c in cs],
                        x=[g_cat[c] for c in cs],
                        orientation="h",
                        marker_color=[COLOR_CAT.get(c, "#888") for c in cs],
                        text=[fmt(g_cat[c]) for c in cs],
                        textposition="outside",
                        textfont=dict(color="#888", size=11,
                                      family="Space Grotesk"),
                    ))
                    fig2.update_layout(
                        title=dict(
                            text="Gastos por Categoria",
                            font=dict(color="#E2E8F0", size=14,
                                      family="Space Grotesk")
                        ),
                        height=300,
                        paper_bgcolor="rgba(0,0,0,0)",
                        plot_bgcolor="rgba(0,0,0,0)",
                        font=dict(color="#888", family="Space Grotesk"),
                        xaxis=dict(gridcolor="#141414"),
                        yaxis=dict(gridcolor="#141414"),
                        margin=dict(t=50, b=20, l=10, r=100),
                    )
                    st.plotly_chart(fig2, use_container_width=True)

            st.markdown('<div class="sec-title">Evolucion Temporal</div>',
                        unsafe_allow_html=True)
            df_a = pd.DataFrame(st.session_state.txs)
            df_a["fecha"] = pd.to_datetime(df_a["fecha"])
            df_a = df_a.sort_values("fecha")
            df_i2 = (df_a[df_a["tipo"] == "Ingreso"]
                     .groupby("fecha")["monto"].sum().reset_index())
            df_g2 = (df_a[df_a["tipo"] == "Gasto"]
                     .groupby("fecha")["monto"].sum().reset_index())
            fig3 = go.Figure()
            if not df_i2.empty:
                fig3.add_trace(go.Scatter(
                    x=df_i2["fecha"], y=df_i2["monto"], name="Ingresos",
                    line=dict(color="#EEFF00", width=2.5),
                    mode="lines+markers",
                    marker=dict(size=7, color="#EEFF00",
                                line=dict(width=2, color="#060606")),
                    fill="tozeroy", fillcolor="rgba(238,255,0,0.05)"
                ))
            if not df_g2.empty:
                fig3.add_trace(go.Scatter(
                    x=df_g2["fecha"], y=df_g2["monto"], name="Gastos",
                    line=dict(color="#FF3366", width=2.5),
                    mode="lines+markers",
                    marker=dict(size=7, color="#FF3366",
                                line=dict(width=2, color="#060606")),
                    fill="tozeroy", fillcolor="rgba(255,51,102,0.05)"
                ))
            fig3.update_layout(height=280, **LP)
            st.plotly_chart(fig3, use_container_width=True)

    # ── TAB 4: POR MES ─────────────────────────────────────
    with tab4:
        st.markdown('<div class="sec-title">Resumen Mensual</div>',
                    unsafe_allow_html=True)
        if not st.session_state.txs:
            st.info("Registra movimientos para ver el resumen mensual")
        else:
            meses_d2 = sorted(
                set(x["fecha"][:7] for x in st.session_state.txs), reverse=True
            )
            mes_sel = st.selectbox("Selecciona el mes", meses_d2)
            tx_m = [x for x in st.session_state.txs
                    if x["fecha"].startswith(mes_sel)]
            ti_m  = total_i(tx_m)
            tg_m  = total_g(tx_m)
            bal_m = ti_m - tg_m
            aho_m = pct_ahorro(tx_m)

            m1, m2, m3, m4 = st.columns(4)
            m1.metric("Ingresos",    fmt(ti_m))
            m2.metric("Gastos",      fmt(tg_m))
            m3.metric("Balance",     fmt(bal_m), delta=f"{aho_m}% ahorro")
            m4.metric("Movimientos", len(tx_m))

            salud   = min(100.0, max(0.0, aho_m))
            c_s     = ("#00FFCC" if salud >= 20
                       else "#FBBF24" if salud >= 0
                       else "#FF3366")
            label_s = ("Finanzas saludables" if salud >= 20
                       else "Ajusta tus gastos" if salud >= 0
                       else "Gastos superan ingresos")
            emoji_s = "💚" if salud >= 20 else "⚠️" if salud >= 0 else "🔴"

            st.markdown(f"""
            <div style="background:#0A0A0A;border:1.5px solid #141414;
                        border-radius:12px;padding:20px 24px;margin:16px 0;">
                <div style="display:flex;justify-content:space-between;margin-bottom:8px;">
                    <span style="font-size:12px;font-weight:800;text-transform:uppercase;
                                 letter-spacing:0.1em;color:#333;">Salud Financiera</span>
                    <span style="font-size:13px;font-weight:800;color:{c_s};">
                        {emoji_s} {label_s} · {salud:.1f}%
                    </span>
                </div>
                <div class="prog-wrap">
                    <div class="prog-fill" style="width:{salud}%;background:{c_s};"></div>
                </div>
            </div>
            """, unsafe_allow_html=True)

            g_m = {}
            for tx in tx_m:
                if tx["tipo"] == "Gasto":
                    g_m[tx["categoria"]] = g_m.get(tx["categoria"], 0) + tx["monto"]

            if g_m:
                st.markdown('<div class="sec-title">Top Gastos del Mes</div>',
                            unsafe_allow_html=True)
                for cat, val in sorted(g_m.items(), key=lambda x: -x[1]):
                    p_g = (val / tg_m * 100) if tg_m > 0 else 0.0
                    p_i = (val / ti_m * 100) if ti_m > 0 else 0.0
                    c   = COLOR_CAT.get(cat, "#888")
                    alerta = (
                        f'<span style="color:#FF3366;font-size:11px;font-weight:900;'
                        f'margin-left:8px;background:rgba(255,51,102,0.12);'
                        f'padding:2px 7px;border-radius:4px;">'
                        f'⚠️ {p_i:.1f}% de ingresos</span>'
                        if p_i >= 30 else
                        f'<span style="color:#444;font-size:11px;font-weight:700;'
                        f'margin-left:8px;">{p_i:.1f}% de ingresos</span>'
                    )
                    lbl = cat_label(cat)
                    st.markdown(f"""
                    <div style="background:#0A0A0A;border:1.5px solid #141414;
                                border-radius:10px;padding:14px 18px;margin-bottom:8px;">
                        <div style="display:flex;justify-content:space-between;
                                    align-items:center;margin-bottom:6px;flex-wrap:wrap;gap:4px;">
                            <span style="color:#E2E8F0;font-size:14px;font-weight:800;">
                                {lbl}{alerta}
                            </span>
                            <span style="color:{c};font-size:14px;font-weight:900;">
                                {fmt(val)}
                                <span style="opacity:0.5;font-size:12px;">
                                    ({p_g:.1f}% gastos)
                                </span>
                            </span>
                        </div>
                        <div class="prog-wrap">
                            <div class="prog-fill"
                                 style="width:{p_g}%;background:{c};"></div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

    # ── TAB 5: EXPORTAR ────────────────────────────────────
    with tab5:
        st.markdown('<div class="sec-title">Exportar Reporte</div>',
                    unsafe_allow_html=True)
        if not st.session_state.txs:
            st.markdown("""
            <div style="text-align:center;padding:40px 20px;">
                <div style="font-size:3rem;">📥</div>
                <div style="font-size:15px;font-weight:700;color:#555;margin-top:12px;">
                    Sin datos para exportar. Registra movimientos primero.
                </div>
            </div>
            """, unsafe_allow_html=True)
        else:
            df_exp = pd.DataFrame(st.session_state.txs)
            col_map = {
                "tipo": "Tipo", "descripcion": "Descripcion",
                "monto": "Monto", "categoria": "Categoria",
                "fecha": "Fecha", "nota": "Nota", "moneda": "Moneda",
            }
            df_exp = df_exp.rename(columns={
                k: v for k, v in col_map.items() if k in df_exp.columns
            })
            st.dataframe(df_exp, use_container_width=True, hide_index=True)

            d1, d2 = st.columns(2)
            with d1:
                csv_data = df_exp.to_csv(index=False, encoding="utf-8-sig")
                st.download_button(
                    "⬇️ Descargar CSV",
                    data=csv_data,
                    file_name=f"finanzapp_{date.today()}.csv",
                    mime="text/csv",
                    use_container_width=True
                )
            with d2:
                buf = io.BytesIO()
                with pd.ExcelWriter(buf, engine="openpyxl") as writer:
                    df_exp.to_excel(writer, index=False, sheet_name="Movimientos")
                    res_mes = []
                    for mes in sorted(
                            set(x["fecha"][:7] for x in st.session_state.txs)):
                        tx_m2 = [x for x in st.session_state.txs
                                 if x["fecha"].startswith(mes)]
                        res_mes.append({
                            "Mes":       mes,
                            "Ingresos":  total_i(tx_m2),
                            "Gastos":    total_g(tx_m2),
                            "Balance":   balance(tx_m2),
                            "% Ahorro":  pct_ahorro(tx_m2),
                        })
                    pd.DataFrame(res_mes).to_excel(
                        writer, index=False, sheet_name="Resumen Mensual"
                    )
                buf.seek(0)
                st.download_button(
                    "⬇️ Descargar Excel (.xlsx)",
                    data=buf,
                    file_name=f"finanzapp_{date.today()}.xlsx",
                    mime=(
                        "application/vnd.openxmlformats-officedocument"
                        ".spreadsheetml.sheet"
                    ),
                    use_container_width=True
                )

            st.markdown("""
            <div class="info-box" style="margin-top:16px;">
                <div class="info-box-title">📊 Sobre el archivo Excel</div>
                <div class="info-box-desc">
                    Incluye <strong>2 hojas</strong>: todos los movimientos detallados
                    y resumen mensual con ingresos, gastos, balance y porcentaje de ahorro.
                </div>
            </div>
            """, unsafe_allow_html=True)

    # Nota privacidad
    st.markdown("""
    <div class="info-box" style="margin-top:24px;">
        <div class="info-box-title">🔒 Datos 100% personales y privados</div>
        <div class="info-box-desc">
            Cada usuario que abra esta app ve <strong>unicamente sus propios datos</strong>.
            Los movimientos no se comparten entre usuarios ni se guardan en un servidor central.
            Cada sesion es completamente independiente y privada.
        </div>
    </div>
    <div style="height:40px;"></div>
    """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)
