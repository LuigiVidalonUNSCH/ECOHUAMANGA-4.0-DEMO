from pathlib import Path
import base64
import hashlib
import pandas as pd
import numpy as np
import plotly.express as px
import streamlit as st

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"

# Ilustraciones SVG embebidas: evitan FileNotFoundError en despliegues de Streamlit Cloud.
GALLERY_SVG = {
    "territorio": "PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2NDAgMzAwIj48ZGVmcz48bGluZWFyR3JhZGllbnQgaWQ9ImciIHgyPSIxIiB5Mj0iMSI+PHN0b3Agc3RvcC1jb2xvcj0iI2RmZjZlOCIvPjxzdG9wIG9mZnNldD0iMSIgc3RvcC1jb2xvcj0iI2I4ZTdjZiIvPjwvbGluZWFyR3JhZGllbnQ+PC9kZWZzPjxyZWN0IHdpZHRoPSI2NDAiIGhlaWdodD0iMzAwIiByeD0iMjgiIGZpbGw9InVybCgjZykiLz48Y2lyY2xlIGN4PSI1MjAiIGN5PSI2MiIgcj0iMzQiIGZpbGw9IiNmZmQzNmUiLz48cGF0aCBkPSJNMCAyMjAgUTEzMCAxNTAgMjYwIDIyMCBUNTIwIDIxMCBUNzAwIDIwNSBWMzAwIEgwIiBmaWxsPSIjOGRjOWE1Ii8+PHBhdGggZD0iTTAgMjUwIFExNDAgMTk1IDI4MCAyNTAgVDU2MCAyNDUgVDcwMCAyMzAgVjMwMCBIMCIgZmlsbD0iIzRiOWQ3NiIvPjxnIGZpbGw9IiNmZmYiIHN0cm9rZT0iIzE3NmI1MCIgc3Ryb2tlLXdpZHRoPSI1Ij48cmVjdCB4PSI5MCIgeT0iMTIwIiB3aWR0aD0iMTA1IiBoZWlnaHQ9IjExNSIgcng9IjEzIi8+PHJlY3QgeD0iMjIyIiB5PSI5NSIgd2lkdGg9IjEwNSIgaGVpZ2h0PSIxNDAiIHJ4PSIxMyIvPjxyZWN0IHg9IjM1NCIgeT0iMTMyIiB3aWR0aD0iMTA1IiBoZWlnaHQ9IjEwMyIgcng9IjEzIi8+PC9nPjxnIGZpbGw9IiMxNzZiNTAiPjxyZWN0IHg9Ijc4IiB5PSIxMDgiIHdpZHRoPSIxMjkiIGhlaWdodD0iMTciIHJ4PSI4Ii8+PHJlY3QgeD0iMjEwIiB5PSI4MyIgd2lkdGg9IjEyOSIgaGVpZ2h0PSIxNyIgcng9IjgiLz48cmVjdCB4PSIzNDIiIHk9IjEyMCIgd2lkdGg9IjEyOSIgaGVpZ2h0PSIxNyIgcng9IjgiLz48L2c+PGcgZmlsbD0ibm9uZSIgc3Ryb2tlPSIjMTY4NTY1IiBzdHJva2Utd2lkdGg9IjkiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCI+PHBhdGggZD0iTTEyMSAxNjUgbDIyIC0xOCAyMiAxOCAtMjIgMzV6Ii8+PHBhdGggZD0iTTI1MiAxNTAgcTIwIC0yNSA0MiAwIHEtMjAgMzAgLTQyIDB6Ii8+PHBhdGggZD0iTTM4MiAxNzEgcTIwIC0yMiA0MiAwIHEtMjAgMjggLTQyIDB6Ii8+PC9nPjxnIGZpbGw9IiMxNzZiNTAiPjxwYXRoIGQ9Ik01MTUgMjI1IHEtMjUgLTQ1IDEwIC03MyBxMzggMzIgMTAgNzN6Ii8+PHBhdGggZD0iTTU1MCAyMjUgcS04IC0zOCAyOCAtNTQgcTIwIDM2IC0xMiA1NnoiLz48L2c+PHBhdGggZD0iTTUwMCAyNDIgUTUzNSAyMTUgNTgwIDI0MCIgZmlsbD0ibm9uZSIgc3Ryb2tlPSIjMTc2YjUwIiBzdHJva2Utd2lkdGg9IjciIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIvPjwvc3ZnPg==",
    "analitica": "PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2NDAgMzAwIj48cmVjdCB3aWR0aD0iNjQwIiBoZWlnaHQ9IjMwMCIgcng9IjI4IiBmaWxsPSIjZThmNGZhIi8+PGNpcmNsZSBjeD0iNTIwIiBjeT0iNjAiIHI9IjM2IiBmaWxsPSIjZmZkMzZlIi8+PHJlY3QgeD0iNzAiIHk9IjQyIiB3aWR0aD0iNTAwIiBoZWlnaHQ9IjIyMCIgcng9IjIwIiBmaWxsPSIjZmZmIiBzdHJva2U9IiNkMWU1ZWMiIHN0cm9rZS13aWR0aD0iNCIvPjxwYXRoIGQ9Ik0xMTAgMjE4IEg1MzAgTTExMCAxODAgSDUzMCBNMTEwIDE0MiBINTMwIE0xMTAgMTA0IEg1MzAiIHN0cm9rZT0iI2RiZTllZSIgc3Ryb2tlLXdpZHRoPSIzIi8+PGc+PHJlY3QgeD0iMTQ1IiB5PSIxNTgiIHdpZHRoPSI1NSIgaGVpZ2h0PSI2MCIgcng9IjgiIGZpbGw9IiM3Y2M1YTAiLz48cmVjdCB4PSIyMzAiIHk9IjEyNCIgd2lkdGg9IjU1IiBoZWlnaHQ9Ijk0IiByeD0iOCIgZmlsbD0iIzI5OWM3OCIvPjxyZWN0IHg9IjMxNSIgeT0iOTAiIHdpZHRoPSI1NSIgaGVpZ2h0PSIxMjgiIHJ4PSI4IiBmaWxsPSIjZjJiODRiIi8+PHJlY3QgeD0iNDAwIiB5PSIxMzciIHdpZHRoPSI1NSIgaGVpZ2h0PSI4MSIgcng9IjgiIGZpbGw9IiNmMTg0NjkiLz48L2c+PHBhdGggZD0iTTE0MiA5MiBRMjMwIDY1IDI2MCA5OCBUNDAwIDc4IFQ1MDUgOTAiIGZpbGw9Im5vbmUiIHN0cm9rZT0iIzE3NmI1MCIgc3Ryb2tlLXdpZHRoPSI3IiBzdHJva2UtbGluZWNhcD0icm91bmQiLz48ZyBmaWxsPSIjMTc2YjUwIj48Y2lyY2xlIGN4PSIxNDIiIGN5PSI5MiIgcj0iNyIvPjxjaXJjbGUgY3g9IjI2MCIgY3k9Ijk4IiByPSI3Ii8+PGNpcmNsZSBjeD0iNDAwIiBjeT0iNzgiIHI9IjciLz48Y2lyY2xlIGN4PSI1MDUiIGN5PSI5MCIgcj0iNyIvPjwvZz48L3N2Zz4=",
    "futuro": "PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2NDAgMzAwIj48cmVjdCB3aWR0aD0iNjQwIiBoZWlnaHQ9IjMwMCIgcng9IjI4IiBmaWxsPSIjZmZmMmRjIi8+PGNpcmNsZSBjeD0iNTI1IiBjeT0iNjIiIHI9IjM2IiBmaWxsPSIjZjZjNDVkIi8+PHBhdGggZD0iTTAgMjM1IFExMjAgMTkwIDI0MCAyMzIgVDQ4MCAyMjUgVDY4MCAyMTggVjMwMCBIMCIgZmlsbD0iI2YzZDY5YiIvPjxyZWN0IHg9IjgwIiB5PSI4MiIgd2lkdGg9IjIxMCIgaGVpZ2h0PSIxNjAiIHJ4PSIxOCIgZmlsbD0iI2ZmZiIgc3Ryb2tlPSIjZjBkN2E1IiBzdHJva2Utd2lkdGg9IjQiLz48cmVjdCB4PSIzNTAiIHk9IjgyIiB3aWR0aD0iMjEwIiBoZWlnaHQ9IjE2MCIgcng9IjE4IiBmaWxsPSIjZmZmIiBzdHJva2U9IiNmMGQ3YTUiIHN0cm9rZS13aWR0aD0iNCIvPjxnIGZpbGw9IiMxYjgwNWQiPjxyZWN0IHg9IjExMiIgeT0iMTc0IiB3aWR0aD0iMjgiIGhlaWdodD0iNDIiIHJ4PSI2Ii8+PHJlY3QgeD0iMTU1IiB5PSIxNDUiIHdpZHRoPSIyOCIgaGVpZ2h0PSI3MSIgcng9IjYiLz48cmVjdCB4PSIxOTgiIHk9IjExNiIgd2lkdGg9IjI4IiBoZWlnaHQ9IjEwMCIgcng9IjYiLz48L2c+PHBhdGggZD0iTTM4MCAxOTUgUTQyNSAxNjggNDUwIDE4MCBUNTIwIDEyMCIgZmlsbD0ibm9uZSIgc3Ryb2tlPSIjZTI3YjU2IiBzdHJva2Utd2lkdGg9IjkiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIvPjxwYXRoIGQ9Ik00OTUgMTIxIGwyOCAtMiAtNCAyOCIgZmlsbD0ibm9uZSIgc3Ryb2tlPSIjZTI3YjU2IiBzdHJva2Utd2lkdGg9IjkiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIvPjxnIGZpbGw9IiMxYjgwNWQiPjxjaXJjbGUgY3g9IjQyMCIgY3k9IjE4MCIgcj0iNyIvPjxjaXJjbGUgY3g9IjQ2NSIgY3k9IjE3NyIgcj0iNyIvPjwvZz48L3N2Zz4=",
}
ORG = ["QRESIDUOS_ALIMENTOS", "QRESIDUOS_MALEZA", "QRESIDUOS_OTROS_ORGANICOS"]
REC = [
    "QRESIDUOS_PAPEL_BLANCO", "QRESIDUOS_PAPEL_PERIODICO", "QRESIDUOS_PAPEL_MIXTO",
    "QRESIDUOS_CARTON_BLANCO", "QRESIDUOS_CARTON_MARRON", "QRESIDUOS_CARTON_MIXTO",
    "QRESIDUOS_VIDRIO_TRANSPARENTE", "QRESIDUOS_VIDRIO_OTROS_COLORES", "QRESIDUOS_VIDRIOS_OTROS",
    "QRESIDUOS_TEREFLATO_POLIETILENO", "QRESIDUOS_POLIETILENO_ALTA_DENSIDAD",
    "QRESIDUOS_POLIETILENO_BAJA_DENSIDAD", "QRESIDUOS_POLIPROPILENO", "QRESIDUOS_POLIESTIRENO",
    "QRESIDUOS_POLICLORURO_VINILO", "QRESIDUOS_TETRABRICK", "QRESIDUOS_LATA",
    "QRESIDUOS_METALES_FERROSOS", "QRESIDUOS_ALUMINIO", "QRESIDUOS_OTROS_METALES"
]
APPROVED_CODES = {f"050{i:02d}" for i in range(101, 117)}

st.set_page_config(page_title="ECOHUAMANGA | Plataforma territorial", page_icon="♻️", layout="wide", initial_sidebar_state="expanded")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Nunito+Sans:wght@400;500;600;700;800;900&family=Outfit:wght@500;600;700;800;900&display=swap');
:root{
 --forest:#124b3c;--green:#168565;--mint:#e4f7ee;--lime:#b9e6c9;
 --ink:#173b34;--muted:#61776e;--paper:#f5faf6;--orange:#f4b544;
 --coral:#f0785e;--blue:#dff2f7;--line:#dcebe1;--white:#fff;
}
html,body,[class*="css"]{font-family:'Nunito Sans',sans-serif;color:var(--ink)}
.stApp{background:radial-gradient(circle at 92% 5%,#e8f8ef 0,transparent 23%),linear-gradient(180deg,#f7fbf8 0%,#f1f8f3 100%)}
.block-container{max-width:1580px;padding-top:1.2rem;padding-bottom:4rem;padding-left:clamp(1rem,3vw,3.2rem);padding-right:clamp(1rem,3vw,3.2rem)}
[data-testid="stSidebar"]{background:linear-gradient(180deg,#e6f5eb 0%,#f2f8ef 55%,#fff8e8 100%);border-right:1px solid #d5e8db}
[data-testid="stSidebar"] h1,[data-testid="stSidebar"] h2{font-family:'Outfit',sans-serif;color:var(--forest);font-weight:900}
[data-testid="stSidebar"] [data-testid="stRadio"] label{font-size:1rem;font-weight:700;padding:.2rem 0}
[data-testid="stSidebar"] [data-testid="stRadio"] label:hover{color:var(--green)}
.hero{background:linear-gradient(112deg,#0e493b 0%,#13795a 53%,#20a078 100%);color:#fff;padding:clamp(28px,5vw,64px);border-radius:30px;position:relative;overflow:hidden;margin-bottom:28px;box-shadow:0 18px 44px #14583b24;border:1px solid #ffffff30;min-height:280px}
.hero:before{content:'';position:absolute;width:410px;height:410px;border-radius:50%;right:-90px;top:-190px;background:#ffffff12;box-shadow:0 0 0 34px #ffffff0a,0 0 0 74px #ffffff08}
.hero:after{content:'♻';position:absolute;right:5%;top:2%;font-size:clamp(130px,18vw,250px);opacity:.13;line-height:1;transform:rotate(-12deg)}
.eyebrow{font-size:.82rem;font-weight:900;letter-spacing:.16em;text-transform:uppercase;color:#c9f5d9}
.hero h1{font-family:'Outfit',sans-serif;font-size:clamp(2.7rem,6.4vw,5.5rem);line-height:.98;font-weight:900;color:white;margin:.65rem 0 1rem;letter-spacing:-.04em;position:relative;z-index:1}
.hero p{font-size:clamp(1.08rem,2vw,1.42rem);max-width:850px;color:#e9fff1;line-height:1.5;position:relative;z-index:1}
.hero .hero-foot{display:inline-block;margin-top:20px;font-weight:900;letter-spacing:.055em;color:#154c3b;background:#d8f6df;border-radius:999px;padding:10px 16px;position:relative;z-index:1}
.section-kicker{display:inline-block;color:#116f53;background:#ddf5e7;border-radius:999px;padding:6px 12px;font-size:.76rem;font-weight:900;letter-spacing:.12em;text-transform:uppercase;margin:0 0 9px}
h1,h2,h3{font-family:'Outfit',sans-serif;color:var(--forest);letter-spacing:-.02em}
h1{font-size:clamp(2rem,4vw,3.1rem)!important;font-weight:900!important}
h2{font-size:clamp(1.55rem,3vw,2.25rem)!important;font-weight:850!important}
h3{font-size:1.22rem!important;font-weight:850!important}
p,li{font-size:1.02rem;line-height:1.65}
.card{background:linear-gradient(145deg,#fff 0%,#f7fcf8 100%);border:1px solid #dcebe1;border-radius:22px;padding:23px 24px;height:100%;box-shadow:0 9px 26px #1a5d3c0c;transition:transform .18s ease,box-shadow .18s ease}
.card:hover{transform:translateY(-4px);box-shadow:0 16px 34px #1a5d3c18;border-color:#a9d9bd}
.card .icon{font-size:2.25rem;display:inline-flex;background:#e2f7e9;border-radius:16px;padding:9px 12px}.card h3{margin:.65rem 0 .35rem}.card p{color:#536d62;line-height:1.6}
.callout{background:linear-gradient(100deg,#fff4d9,#fffaf0);border:1px solid #f5dfac;border-left:6px solid var(--orange);border-radius:16px;padding:17px 20px;color:#5c4b2e;margin:14px 0 20px}
.good{background:linear-gradient(100deg,#e1f6e9,#f4fcf5);border:1px solid #c7e9d1;border-left:6px solid #27845c;border-radius:16px;padding:15px 18px;color:#214f3c}
div[data-testid="stMetric"]{background:linear-gradient(145deg,#fff,#f6fcf7);border:1px solid #dcebe1;border-radius:20px;padding:18px 20px;box-shadow:0 8px 24px #163e2b0b;min-height:112px}
div[data-testid="stMetricLabel"]{font-weight:800;color:#526e61;font-size:.95rem}
div[data-testid="stMetricValue"]{font-family:'Outfit',sans-serif;color:var(--forest);font-size:clamp(1.55rem,3vw,2.25rem);font-weight:850}
.stButton>button,.stDownloadButton>button{border-radius:14px;min-height:48px;font-weight:850;border:1px solid #c9e2d2;background:#fff;transition:all .15s ease}
.stButton>button:hover,.stDownloadButton>button:hover{border-color:#168565;color:#11674c;box-shadow:0 6px 16px #16856518}
.stButton>button[kind="primary"]{background:linear-gradient(100deg,#137956,#20a078);border-color:#168565;color:white}
.stTabs [data-baseweb="tab-list"]{gap:8px;background:#e7f4eb;padding:7px;border-radius:16px}
.stTabs [data-baseweb="tab"]{border-radius:12px;font-weight:800;padding:9px 16px}
.stTabs [aria-selected="true"]{background:#fff!important;color:#126c50!important;box-shadow:0 3px 10px #174c3510}
.stSelectbox label,.stNumberInput label,.stSlider label,.stRadio label{font-weight:800;color:#244f40}
[data-testid="stDataFrame"]{border:1px solid #dce8de;border-radius:16px;overflow:hidden;background:#fff}
[data-testid="stExpander"]{background:#fff;border:1px solid #dcebe1;border-radius:15px}
.stAlert{border-radius:16px}
small,.caption{color:var(--muted)}
div[data-testid="stPlotlyChart"]{background:#fff;border:1px solid #e0ece4;border-radius:18px;padding:8px;box-shadow:0 7px 22px #1a5d3c09}
.visual-illustration{background:linear-gradient(135deg,#e7f8ed,#f7fcf8);border:1px solid #d8ebdf;border-radius:20px;padding:10px 10px 0;margin-bottom:10px;overflow:hidden}
.visual-illustration img{display:block;width:100%;height:auto;max-height:190px;object-fit:contain}
.stApp,.stMarkdown,.stMarkdown p,.stMarkdown li,[data-testid="stWidgetLabel"],[data-testid="stWidgetLabel"] p{color:#24483c}
[data-testid="stSlider"] [data-baseweb="slider"] div[role="slider"]{background:#168565;border-color:#168565}
[data-testid="stTabs"] button{color:#24483c!important;font-weight:800}
.stAlert p{color:#304c40!important}
[data-testid="stExpander"] summary{color:#24483c!important;font-weight:800}

@media(max-width:760px){
 .block-container{padding:1rem .75rem 2rem}
 .hero{border-radius:20px;padding:26px 21px;min-height:unset}
 .hero:after{right:-2%;top:8%;font-size:110px}
 .hero h1{font-size:2.55rem!important;max-width:90%}
 .hero p{font-size:1rem;max-width:95%}
 .hero .hero-foot{font-size:.72rem;line-height:1.5;border-radius:14px}
 .card{padding:18px;border-radius:17px}
 div[data-testid="stMetric"]{padding:14px;min-height:95px}
 div[data-testid="stMetricValue"]{font-size:1.45rem}
 .stTabs [data-baseweb="tab-list"]{overflow-x:auto;flex-wrap:nowrap}
 .stTabs [data-baseweb="tab"]{white-space:nowrap}
}
@media(prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}
</style>
""", unsafe_allow_html=True)

@st.cache_data(show_spinner="Validando los archivos territoriales…")
def load_data():
    g = pd.read_csv(DATA / "generacion_residuos_2014_2024.csv", sep=";", encoding="cp1252", dtype={"UBIGEO": str})
    c = pd.read_csv(DATA / "composicion_residuos_2019_2024.csv", sep=";", encoding="cp1252", dtype={"UBIGEO": str})
    for d in (g, c):
        d["UBIGEO"] = d["UBIGEO"].astype(str).str.replace(r"\.0$", "", regex=True).str.zfill(6)
        for col in ["DEPARTAMENTO", "PROVINCIA", "DISTRITO"]:
            d[col] = d[col].astype(str).str.strip().str.upper()
    g = g[(g.DEPARTAMENTO == "AYACUCHO") & (g.PROVINCIA == "HUAMANGA")]
    c = c[(c.DEPARTAMENTO == "AYACUCHO") & (c.PROVINCIA == "HUAMANGA")]
    year = int(g.PERIODO.max())
    latest = g[(g.PERIODO == year) & (g.UBIGEO.isin(APPROVED_CODES))][["UBIGEO", "DISTRITO", "POB_TOTAL", "QRESIDUOS_MUN"]].copy()
    if set(latest.UBIGEO) != APPROVED_CODES or latest.UBIGEO.nunique() != 16:
        missing = sorted(APPROVED_CODES - set(latest.UBIGEO))
        extra = sorted(set(latest.UBIGEO) - APPROVED_CODES)
        raise ValueError(f"El año {year} no coincide con el catálogo aprobado. Faltantes: {missing}; adicionales: {extra}")
    hist = c[(c.PERIODO.between(2019, 2023)) & (c.UBIGEO.isin(APPROVED_CODES))].copy()
    if hist.empty:
        raise ValueError("No hay registros históricos de composición 2019–2023 para los 16 UBIGEO aprobados.")
    hist["ORG"] = hist[ORG].sum(axis=1)
    hist["REC"] = hist[REC].sum(axis=1)
    prof = hist.groupby("UBIGEO")[["QRESIDUOS_DOM", "ORG", "REC"]].sum()
    prof["SH_ORG"] = np.where(prof.QRESIDUOS_DOM > 0, prof.ORG / prof.QRESIDUOS_DOM, 0)
    prof["SH_REC"] = np.where(prof.QRESIDUOS_DOM > 0, prof.REC / prof.QRESIDUOS_DOM, 0)
    d = latest.merge(prof[["SH_ORG", "SH_REC"]], left_on="UBIGEO", right_index=True, validate="one_to_one")
    d["POT_ORG"] = d.QRESIDUOS_MUN * d.SH_ORG
    d["POT_REC"] = d.QRESIDUOS_MUN * d.SH_REC
    d["W_GENERACION"] = d.QRESIDUOS_MUN / d.QRESIDUOS_MUN.sum()
    d["W_POBLACION"] = d.POB_TOTAL / d.POB_TOTAL.sum()
    pot = d.POT_ORG + d.POT_REC
    d["W_POTENCIAL"] = pot / pot.sum()
    d["INDICE"] = 100 * (.60*d.W_GENERACION + .20*d.W_POBLACION + .20*d.W_POTENCIAL)
    return d.sort_values("INDICE", ascending=False).reset_index(drop=True), year, g, c


def _district_history(gen_raw, ubigeo):
    x = gen_raw[(gen_raw.UBIGEO == ubigeo)].copy()
    x = x.sort_values("PERIODO")
    x["QRESIDUOS_MUN"] = pd.to_numeric(x["QRESIDUOS_MUN"], errors="coerce")
    x = x.dropna(subset=["PERIODO", "QRESIDUOS_MUN"])
    # Flag only extreme observations for model fitting; preserve them in the displayed history.
    vals = x["QRESIDUOS_MUN"].to_numpy(dtype=float)
    flags = []
    for i, value in enumerate(vals):
        peer = np.delete(vals, i)
        peer = peer[np.isfinite(peer) & (peer > 0)]
        med = float(np.median(peer)) if len(peer) else np.nan
        flags.append(bool(np.isfinite(med) and med > 0 and (value < 0.20 * med or value > 5.0 * med)))
    x["ANOMALIA_REVISION"] = flags
    return x

def _fit_robust_trend(history):
    fit = history[(~history.ANOMALIA_REVISION) & (history.QRESIDUOS_MUN > 0)]
    if len(fit) < 3:
        fit = history[history.QRESIDUOS_MUN > 0]
    years = fit.PERIODO.to_numpy(dtype=float)
    values = fit.QRESIDUOS_MUN.to_numpy(dtype=float)
    if len(values) < 2:
        last = float(values[-1]) if len(values) else 0.0
        return last, 0.0, np.nan, fit
    slope, intercept = np.polyfit(years, values, 1)
    fitted = intercept + slope * years
    residuals = values - fitted
    sigma = float(np.sqrt(np.mean(residuals ** 2))) if len(residuals) else 0.0
    return float(intercept), float(slope), sigma, fit

def forecast_district(gen_raw, ubigeo, target_year):
    history = _district_history(gen_raw, ubigeo)
    if history.empty:
        raise ValueError("No hay historial para el distrito seleccionado.")
    intercept, slope, sigma, fit = _fit_robust_trend(history)
    latest_year = int(history.PERIODO.max())
    latest_row = history[history.PERIODO == latest_year].iloc[-1]
    latest_value = float(latest_row.QRESIDUOS_MUN)
    horizon = max(0, int(target_year) - latest_year)
    trend_estimate = max(0.0, intercept + slope * int(target_year))
    # Select the model with lower chronological backtest error; persistence is a legitimate forecast baseline.
    validation = backtest_forecast(gen_raw)
    use_persistence = (validation["n"] > 0 and np.isfinite(validation["persistence_mae"])
                       and validation["persistence_mae"] <= validation["trend_mae"])
    estimate = latest_value if use_persistence else trend_estimate
    selected_model = "Persistencia (último dato)" if use_persistence else "Tendencia lineal robusta"
    # Wider uncertainty with horizon; descriptive interval, not a formal guarantee.
    spread = max(sigma, latest_value * 0.03) * np.sqrt(max(1, horizon))
    lower, upper = max(0.0, estimate - 1.96 * spread), max(0.0, estimate + 1.96 * spread)
    change_pct = ((estimate / latest_value) - 1) * 100 if latest_value > 0 else 0.0
    trend_change_pct = ((trend_estimate / latest_value) - 1) * 100 if latest_value > 0 else 0.0
    anomaly_years = history.loc[history.ANOMALIA_REVISION, "PERIODO"].astype(int).tolist()
    return {
        "history": history, "latest_year": latest_year, "latest_value": latest_value,
        "estimate": estimate, "trend_estimate": trend_estimate, "selected_model": selected_model,
        "lower": lower, "upper": upper, "slope": slope,
        "change_pct": change_pct, "trend_change_pct": trend_change_pct,
        "anomaly_years": anomaly_years, "fit_years": fit.PERIODO.astype(int).tolist()
    }

def backtest_forecast(gen_raw):
    # Rolling-origin, one-year-ahead evaluation over 2022–2024. Outliers are excluded only from trend fitting.
    records = []
    for year in [2022, 2023, 2024]:
        train = gen_raw[gen_raw.PERIODO < year]
        actual = gen_raw[gen_raw.PERIODO == year]
        for _, row in actual.iterrows():
            hist = _district_history(train, row.UBIGEO)
            if len(hist) < 3:
                continue
            intercept, slope, _, _ = _fit_robust_trend(hist)
            trend_pred = max(0.0, intercept + slope * year)
            prev = hist[hist.PERIODO == year - 1]
            if prev.empty:
                continue
            naive_pred = float(prev.iloc[-1].QRESIDUOS_MUN)
            records.append({"actual": float(row.QRESIDUOS_MUN), "trend": trend_pred, "persistencia": naive_pred})
    if not records:
        return {"trend_mae": np.nan, "persistence_mae": np.nan, "n": 0}
    b = pd.DataFrame(records)
    return {
        "trend_mae": float(np.mean(np.abs(b.actual - b.trend))),
        "persistence_mae": float(np.mean(np.abs(b.actual - b.persistencia))),
        "n": len(b)
    }

try:
    df, YEAR, gen_raw, comp_raw = load_data()
except Exception as exc:
    st.error("No se pudo validar la base territorial de la demo.")
    st.exception(exc)
    st.stop()

# Data products for transparency
indicators = df[["UBIGEO", "DISTRITO", "POB_TOTAL", "QRESIDUOS_MUN", "POT_ORG", "POT_REC", "INDICE"]].rename(columns={
    "POB_TOTAL":"POBLACION", "QRESIDUOS_MUN":"GENERACION_MUNICIPAL_T_ANO", "POT_ORG":"POTENCIAL_ORGANICO_ESTIMADO_T_ANO",
    "POT_REC":"POTENCIAL_RECICLABLE_ESTIMADO_T_ANO", "INDICE":"INDICE_PRIORIDAD_DESCRIPTIVO"
})

st.sidebar.markdown("# ♻️ ECOHUAMANGA")
st.sidebar.caption("PLATAFORMA DE APOYO A DECISIONES · DEMO ACADÉMICA")
pages = ["Presentación", "Resumen ejecutivo", "Análisis territorial", "Predicción de residuos", "Simulador presupuestario", "Aprende a interpretar", "Metodología y datos"]
default_page = st.session_state.pop("nav_target", "Presentación")
page = st.sidebar.radio("NAVEGACIÓN", pages, index=pages.index(default_page) if default_page in pages else 0)
st.sidebar.divider()
st.sidebar.markdown(f"<div class='good'><b>✓ Base territorial validada</b><br>{len(df)} UBIGEO aprobados · {YEAR}</div>", unsafe_allow_html=True)
st.sidebar.caption("Demo local con archivos CSV. No conecta a Supabase ni representa un sistema municipal operativo.")

# Reusable page banner
st.markdown(f"<div class='hero'><div class='eyebrow'>🌿 AYACUCHO · PROVINCIA DE HUAMANGA</div><h1>ECOHUAMANGA 4.0</h1><p>Conoce tu territorio. Anticipa los residuos. Explora decisiones para una Huamanga más limpia y sostenible.</p><div class='hero-foot'>📍 BASE OBSERVADA: {YEAR} &nbsp; · &nbsp; 16 DISTRITOS &nbsp; · &nbsp; DATOS HISTÓRICOS LOCALES</div></div>", unsafe_allow_html=True)

if page == "Presentación":
    st.markdown("<div class='section-kicker'>Bienvenido / bienvenida</div>", unsafe_allow_html=True)
    st.header("Una mirada más clara para decidir mejor sobre los residuos")
    st.write("ECOHUAMANGA organiza información territorial de los 16 distritos de la provincia de Huamanga y permite explorar cómo podrían priorizarse acciones y distribuirse presupuestos bajo distintos supuestos.")
    st.markdown("<div class='good'><b>🌎 Una plataforma para mirar el territorio con otros ojos.</b><br>Explora datos reales del paquete, compara distritos y prueba escenarios futuros. Cada indicador incluye explicaciones sencillas para que cualquier persona pueda entenderlo.</div>",unsafe_allow_html=True)
    st.markdown("<div style='display:flex;flex-wrap:wrap;gap:10px;margin:16px 0 22px'><span style='background:#dff4e6;color:#145b43;padding:9px 14px;border-radius:999px;font-weight:800'>🧭 Territorio</span><span style='background:#e3f2f8;color:#20576a;padding:9px 14px;border-radius:999px;font-weight:800'>📈 Pronóstico</span><span style='background:#fff0d1;color:#805313;padding:9px 14px;border-radius:999px;font-weight:800'>🧮 Presupuesto</span><span style='background:#fce8df;color:#8d4937;padding:9px 14px;border-radius:999px;font-weight:800'>♻️ Economía circular</span></div>",unsafe_allow_html=True)
    a,b,c = st.columns(3)
    for col, icon, title, body in [
        (a,"🗺️","Conocer el territorio","Compara los 16 distritos, descubre dónde se concentra la generación y reconoce sus diferencias."),
        (b,"📊","Entender los datos","Explora indicadores con gráficos interactivos, explicaciones sencillas y fuentes descargables."),
        (c,"🌱","Anticipar y decidir","Proyecta escenarios futuros y prueba cómo podrían influir la prevención y el presupuesto.")]:
        with col: st.markdown(f"<div class='card'><div class='icon'>{icon}</div><h3>{title}</h3><p>{body}</p></div>",unsafe_allow_html=True)
    st.subheader("Una plataforma para explorar, no solo para mirar")
    gallery_cols = st.columns(3)
    gallery_items = [
        ("territorio", "🌿 Territorio y sostenibilidad", "Visualiza la relación entre los distritos, los residuos y el aprovechamiento de materiales."),
        ("analitica", "📊 Datos que cuentan historias", "Los gráficos interactivos ayudan a detectar diferencias, tendencias y preguntas para investigar."),
        ("futuro", "🔭 Decisiones con mirada al futuro", "Compara escenarios hipotéticos y observa cómo cambian los resultados al modificar supuestos.")
    ]
    for col, (image_key, title, desc) in zip(gallery_cols, gallery_items):
        with col:
            image_data = GALLERY_SVG[image_key]
            st.markdown(
                f"<div class='visual-illustration'><img alt='{title}' src='data:image/svg+xml;base64,{image_data}' /></div>"
                f"<div class='card'><h3>{title}</h3><p>{desc}</p></div>",
                unsafe_allow_html=True
            )
    st.subheader("Objetivos del proyecto")
    o1,o2 = st.columns(2)
    with o1:
        st.markdown("- Integrar y ordenar información histórica disponible de generación y composición de residuos.\n- Ofrecer una lectura comparable de los 16 distritos mediante indicadores transparentes.")
    with o2:
        st.markdown("- Facilitar la exploración de escenarios de asignación presupuestaria.\n- Explicar los resultados de forma comprensible y mostrar los archivos de datos utilizados.")
    st.markdown("<div class='callout'><b>Importante:</b> esta es una demostración académica de apoyo al análisis. Sus estimaciones y simulaciones no son mediciones en tiempo real, una autorización de gasto ni una decisión oficial.</div>",unsafe_allow_html=True)
    st.subheader("Explora la plataforma")
    cols = st.columns(4)
    for col, name, desc in zip(cols, pages[1:5], ["Indicadores generales y tabla distrital.","Comparación con distintos criterios.","Prueba presupuestos y costos supuestos.","Aprende qué significa cada indicador."]):
        with col: st.markdown(f"<div class='card'><h3>{name}</h3><p>{desc}</p></div>",unsafe_allow_html=True)
    if st.button("Ingresar al resumen ejecutivo →", type="primary", use_container_width=True):
        st.session_state["nav_target"] = "Resumen ejecutivo"
        st.rerun()

elif page == "Resumen ejecutivo":
    total = df.QRESIDUOS_MUN.sum(); pop = df.POB_TOTAL.sum(); leader = df.loc[df.QRESIDUOS_MUN.idxmax()]
    st.markdown("<div class='section-kicker'>Vista general</div>",unsafe_allow_html=True)
    st.header("¿Qué está pasando en Huamanga?")
    st.write("Este resumen reúne los principales datos disponibles del último año de generación incluido en los archivos.")
    a,b,c,d = st.columns(4)
    a.metric("Distritos analizados", "16")
    b.metric("Generación municipal", f"{total:,.1f} t/año")
    c.metric("Población registrada", f"{pop:,.0f}")
    d.metric("Año de referencia", str(YEAR))
    st.markdown("<div class='callout'><b>¿Qué significa generación?</b> Es la cantidad estimada o registrada de residuos municipales producidos en un periodo. Aquí se expresa en toneladas por año (t/año).</div>",unsafe_allow_html=True)
    left,right = st.columns([1.35,1])
    with left:
        chart = df.sort_values("QRESIDUOS_MUN",ascending=True)
        fig = px.bar(chart,x="QRESIDUOS_MUN",y="DISTRITO",orientation="h",labels={"QRESIDUOS_MUN":"Toneladas por año","DISTRITO":"Distrito"},color="QRESIDUOS_MUN",color_continuous_scale=["#b8dfc8","#17694e"])
        fig.update_layout(height=570,plot_bgcolor="white",paper_bgcolor="white",margin=dict(l=5,r=5,t=20,b=5),coloraxis_showscale=False)
        st.plotly_chart(fig,use_container_width=True)
    with right:
        st.subheader("En pocas palabras")
        st.metric("Mayor generación",leader.DISTRITO.title())
        st.metric("Generación del distrito",f"{leader.QRESIDUOS_MUN:,.1f} t/año")
        st.metric("Participación del total",f"{leader.QRESIDUOS_MUN/total:.1%}")
        st.markdown("<div class='good'>El gráfico permite reconocer dónde se concentra una mayor cantidad de residuos en el año analizado. No indica por sí solo dónde existe mayor urgencia social o ambiental.</div>",unsafe_allow_html=True)
    st.subheader("Datos por distrito")
    show = indicators.rename(columns={"POBLACION":"Población","GENERACION_MUNICIPAL_T_ANO":"Generación (t/año)","POTENCIAL_ORGANICO_ESTIMADO_T_ANO":"Potencial orgánico* (t)","POTENCIAL_RECICLABLE_ESTIMADO_T_ANO":"Potencial reciclable* (t)","INDICE_PRIORIDAD_DESCRIPTIVO":"Índice de prioridad"})
    st.dataframe(show.style.format({"Población":"{:,.0f}","Generación (t/año)":"{:,.2f}","Potencial orgánico* (t)":"{:,.2f}","Potencial reciclable* (t)":"{:,.2f}","Índice de prioridad":"{:.2f}"}),use_container_width=True,hide_index=True)
    st.caption("* Los potenciales orgánico y reciclable son estimaciones calculadas con perfiles históricos de composición 2019–2023 aplicados a la generación municipal del último año disponible.")

elif page == "Análisis territorial":
    st.markdown("<div class='section-kicker'>Comparación entre distritos</div>",unsafe_allow_html=True)
    st.header("Análisis territorial")
    st.write("El análisis territorial ayuda a comparar distritos con el mismo indicador y reconocer diferencias. El criterio elegido cambia la pregunta que responde el gráfico.")
    options = {"Índice de prioridad (compuesto)":"INDICE","Generación municipal":"QRESIDUOS_MUN","Población":"POB_TOTAL","Potencial orgánico estimado":"POT_ORG","Potencial reciclable estimado":"POT_REC"}
    criterion = st.selectbox("Criterio de comparación",list(options))
    st.info({
        "Índice de prioridad (compuesto)":"Combina tres componentes: 60% participación en generación, 20% participación poblacional y 20% participación en potencial de valorización estimado.",
        "Generación municipal":"Compara cuántas toneladas de residuos municipales se registran por distrito.",
        "Población":"Compara cuántas personas aparecen registradas en cada distrito.",
        "Potencial orgánico estimado":"Compara la cantidad estimada de residuos orgánicos aprovechables según el perfil histórico aplicado.",
        "Potencial reciclable estimado":"Compara la cantidad estimada de materiales reciclables según el perfil histórico aplicado."
    }[criterion])
    col = options[criterion]; v = df.sort_values(col,ascending=True)
    fig = px.bar(v,x=col,y="DISTRITO",orientation="h",color=col,color_continuous_scale=["#b8dfc8","#145a43"],labels={col:criterion,"DISTRITO":"Distrito"})
    fig.update_layout(height=570,plot_bgcolor="white",paper_bgcolor="white",coloraxis_showscale=False,margin=dict(l=5,r=5,t=15,b=5))
    st.plotly_chart(fig,use_container_width=True)
    st.dataframe(v[["UBIGEO","DISTRITO",col]].sort_values(col,ascending=False).rename(columns={col:criterion}),use_container_width=True,hide_index=True)
    st.markdown("<div class='callout'><b>¿Qué es el criterio de comparación?</b> Es la regla o indicador que eliges para ordenar y comparar los distritos. Por ejemplo, puedes compararlos por población o por generación, según la pregunta que quieras responder.</div>",unsafe_allow_html=True)
    st.caption("El índice es descriptivo y exploratorio. No representa una clasificación oficial de vulnerabilidad ni sustituye la evaluación técnica o deliberación municipal.")

elif page == "Predicción de residuos":
    st.markdown("<div class='section-kicker'>Diagnóstico · Pronóstico · Control del pronóstico</div>",unsafe_allow_html=True)
    st.header("Predicción anual de residuos por distrito")
    st.write("Selecciona un distrito y un año posterior a 2024. El cálculo usa el histórico municipal disponible hasta 2024; los años futuros son estimaciones y no datos observados.")
    district_options = df.sort_values("DISTRITO").set_index("DISTRITO")["UBIGEO"].to_dict()
    selected_district = st.selectbox("Distrito que deseas predecir", list(district_options.keys()), key="forecast_district")
    selected_year = st.number_input("Año futuro que deseas predecir", min_value=max(2025, YEAR+1), max_value=max(2040, YEAR+15), value=max(2030, YEAR+1), step=1, key="forecast_year")
    result = forecast_district(gen_raw, district_options[selected_district], int(selected_year))
    hist = result["history"]
    latest = result["latest_value"]
    estimate = result["estimate"]
    change = result["change_pct"]
    trend_label = "crecería" if result["trend_change_pct"] > 2 else ("disminuiría" if result["trend_change_pct"] < -2 else "se mantendría relativamente estable")
    d1,d2,d3,d4 = st.columns(4)
    d1.metric("Último dato observado", f"{latest:,.1f} t/año", f"Año {result['latest_year']}")
    d2.metric(f"Estimación {int(selected_year)}", f"{estimate:,.1f} t/año", f"{change:+.1f}% vs. {result['latest_year']}")
    d3.metric("Cambio anual estimado", f"{result['slope']:+,.1f} t/año")
    d4.metric("Horizonte", f"{int(selected_year)-result['latest_year']} años")
    st.subheader("A. DIAGNÓSTICO — ¿Qué está pasando?")
    a,b = st.columns([1.2,1])
    with a:
        chart_hist = hist[["PERIODO","QRESIDUOS_MUN","ANOMALIA_REVISION"]].copy()
        chart_hist["Tipo"] = np.where(chart_hist.ANOMALIA_REVISION, "Dato para revisión", "Dato histórico")
        fig = px.scatter(chart_hist, x="PERIODO", y="QRESIDUOS_MUN", color="Tipo", color_discrete_map={"Dato histórico":"#167454","Dato para revisión":"#d97706"}, labels={"PERIODO":"Año","QRESIDUOS_MUN":"Generación (t/año)"})
        fig.add_scatter(x=chart_hist.PERIODO, y=chart_hist.QRESIDUOS_MUN, mode="lines", line=dict(color="#9bb7a8",width=1), name="Serie histórica")
        fig.update_layout(height=360,plot_bgcolor="white",paper_bgcolor="white")
        st.plotly_chart(fig,use_container_width=True)
    with b:
        st.markdown(f"<div class='card'><h3>Lectura del diagnóstico</h3><p>En el último año disponible ({result['latest_year']}), <b>{selected_district.title()}</b> registró <b>{latest:,.1f} toneladas</b> de residuos municipales.</p><p>La pendiente histórica estimada es de <b>{result['slope']:+,.1f} toneladas por año</b>. Según la tendencia ajustada, la generación <b>{trend_label}</b> hacia {int(selected_year)}.</p></div>",unsafe_allow_html=True)
        if result["anomaly_years"]:
            st.warning("Se detectaron valores extremos que requieren revisión en: " + ", ".join(map(str,result["anomaly_years"])) + ". Se mantienen visibles, pero se excluyen del ajuste de tendencia.")
        else:
            st.success("No se detectaron valores extremos con la regla de revisión aplicada.")
    st.subheader("B. PRONÓSTICO — ¿Qué podría pasar?")
    st.info(f"Para {int(selected_year)}, el modelo seleccionado (**{result['selected_model']}**) estima **{estimate:,.1f} t/año**, con un intervalo orientativo de **{result['lower']:,.1f} a {result['upper']:,.1f} t/año**. La tendencia lineal alternativa estima {result['trend_estimate']:,.1f} t/año ({result['trend_change_pct']:+.1f}% frente al último registro). El intervalo es orientativo, no una garantía estadística.")
    bt = backtest_forecast(gen_raw)
    if bt["n"]:
        x,y = st.columns(2)
        x.metric("Error absoluto medio · tendencia",f"{bt['trend_mae']:,.1f} t")
        y.metric("Error absoluto medio · persistencia",f"{bt['persistence_mae']:,.1f} t")
        st.caption(f"Validación retrospectiva de un año adelante, 2022–2024, con {bt['n']} observaciones distrito-año. Se selecciona el método con menor error absoluto medio. La tendencia no se fuerza si la persistencia demuestra mejor desempeño.")
    st.subheader("C. CONTROL DEL PRONÓSTICO — ¿Qué podemos cambiar?")
    prevention = st.slider("Reducción de generación mediante prevención y segregación (%)",0,40,10,1,key="district_prevention")
    adjusted = estimate * (1-prevention/100)
    st.metric("Estimación con intervención",f"{adjusted:,.1f} t/año",f"{adjusted-estimate:+,.1f} t frente al escenario tendencial")
    comp = pd.DataFrame({"Escenario":["Tendencial","Con intervención"],"Toneladas estimadas":[estimate,adjusted]})
    fig2=px.bar(comp,x="Escenario",y="Toneladas estimadas",color="Escenario",color_discrete_sequence=["#17694e","#d9a441"],text_auto=".1f")
    fig2.update_layout(showlegend=False,height=300,plot_bgcolor="white",paper_bgcolor="white")
    st.plotly_chart(fig2,use_container_width=True)
    if result["trend_change_pct"] > 10:
        st.warning("ALERTA PREVENTIVA: el escenario alternativo de tendencia supera en más de 10% el último registro observado. Conviene revisar capacidad de recolección, transporte, tratamiento y presupuesto. La base no contiene capacidad instalada para afirmar que habrá colapso.")
    elif result["trend_change_pct"] < -2:
        st.success("La tendencia alternativa indica una posible disminución frente al último registro; aun así, debe mantenerse el seguimiento y verificarse la calidad de los datos.")
    else:
        st.info("La tendencia alternativa se mantiene cerca del último registro. La estabilidad no elimina la necesidad de planificación.")
    st.caption("Metodología: tendencia lineal por distrito sobre datos positivos; observaciones extremas se señalan para revisión y no se usan en el ajuste. Los datos 2014–2024 no permiten asegurar escenarios lejanos; la incertidumbre crece con el horizonte.")

elif page == "Simulador presupuestario":
    st.markdown("<div class='section-kicker'>Diagnóstico · Pronóstico · Control del pronóstico</div>",unsafe_allow_html=True)
    st.header("Simulador presupuestario plurianual")
    st.write("Analiza la brecha de recursos y proyecta cómo cambiarían las necesidades presupuestarias según el crecimiento de residuos, los costos y las metas de valorización.")
    st.markdown("<div class='callout'><b>Transparencia:</b> el paquete no incluye una serie oficial de presupuestos municipales ni costos operativos unitarios. Los importes que ingreses son supuestos de escenario, no presupuesto ejecutado ni tarifas oficiales.</div>",unsafe_allow_html=True)
    tab_diag, tab_forecast, tab_control = st.tabs(["A. Diagnóstico","B. Pronóstico","C. Control del pronóstico"])
    with tab_diag:
        st.subheader("A. DIAGNÓSTICO — ¿Cuál es la situación presupuestaria?")
        st.write(f"Base territorial: {YEAR}. Generación municipal total observada: **{df.QRESIDUOS_MUN.sum():,.1f} t/año**.")
        c1,c2,c3 = st.columns(3)
        with c1: current_budget = st.number_input("Presupuesto anual disponible (S/)",min_value=0.0,max_value=1000000000.0,value=250000.0,step=10000.0,key="diag_budget")
        with c2: cost_org = st.number_input("Costo supuesto por tonelada orgánica (S/)",min_value=1.0,value=250.0,step=10.0,key="diag_cost_org")
        with c3: cost_rec = st.number_input("Costo supuesto por tonelada reciclable (S/)",min_value=1.0,value=450.0,step=10.0,key="diag_cost_rec")
        recovery_goal = st.slider("Meta de valorización del total generado (%)",1,50,20,1,key="diag_recovery")/100
        organic_mix = st.slider("Proporción orgánica dentro de la meta (%)",0,100,55,5,key="diag_mix")/100
        total_waste = float(df.QRESIDUOS_MUN.sum())
        blended_cost = organic_mix*cost_org + (1-organic_mix)*cost_rec
        required_now = total_waste*recovery_goal*blended_cost
        gap = current_budget-required_now
        a,b,c=st.columns(3)
        a.metric("Presupuesto ingresado",f"S/ {current_budget:,.0f}")
        b.metric("Necesidad estimada",f"S/ {required_now:,.0f}")
        c.metric("Brecha estimada",f"S/ {gap:,.0f}", "Superávit supuesto" if gap>=0 else "Déficit supuesto")
        if gap < 0:
            st.warning(f"ALERTA PRESUPUESTARIA: bajo estos supuestos, faltaría aproximadamente S/ {abs(gap):,.0f} para cubrir la meta ingresada.")
        else:
            st.success("Bajo estos supuestos, el presupuesto ingresado cubriría la necesidad estimada. Esto no equivale a una certificación presupuestal.")
        st.caption("Cálculo ilustrativo: generación total × meta de valorización × costo medio ponderado. No incorpora planillas, combustible, flota, infraestructura, disposición final ni otros costos no proporcionados.")
    with tab_forecast:
        st.subheader("B. PRONÓSTICO — ¿Cuánto presupuesto se necesitaría?")
        min_future=max(2025,YEAR+1)
        target_budget_year=st.number_input("Año presupuestario que deseas proyectar",min_value=min_future,max_value=max(2040,YEAR+15),value=max(2030,min_future),step=1,key="budget_forecast_year")
        budget_growth=st.slider("Crecimiento anual supuesto del presupuesto (%)",-10,20,3,1,key="budget_growth")/100
        cost_inflation=st.slider("Incremento anual supuesto de costos (%)",0,20,3,1,key="cost_inflation")/100
        budget_horizon=int(target_budget_year)-YEAR
        district_forecasts=[forecast_district(gen_raw,r.UBIGEO,int(target_budget_year)) for _,r in df.iterrows()]
        projected_waste=float(sum(x["estimate"] for x in district_forecasts))
        projected_budget=current_budget*((1+budget_growth)**budget_horizon)
        projected_cost=blended_cost*((1+cost_inflation)**budget_horizon)
        projected_need=projected_waste*recovery_goal*projected_cost
        projected_gap=projected_budget-projected_need
        a,b,c,d=st.columns(4)
        a.metric("Residuos proyectados",f"{projected_waste:,.0f} t/año")
        b.metric("Presupuesto proyectado",f"S/ {projected_budget:,.0f}")
        c.metric("Necesidad estimada",f"S/ {projected_need:,.0f}")
        d.metric("Brecha proyectada",f"S/ {projected_gap:,.0f}")
        if projected_gap<0:
            st.error("ALERTA: si se mantienen estas metas y supuestos, el presupuesto proyectado sería insuficiente.")
        else:
            st.success("El presupuesto proyectado cubriría la necesidad estimada bajo los supuestos seleccionados.")
        trend_df=pd.DataFrame({"Indicador":["Presupuesto proyectado","Necesidad estimada"],"Soles":[projected_budget,projected_need]})
        fig=px.bar(trend_df,x="Indicador",y="Soles",color="Indicador",color_discrete_sequence=["#17694e","#d9a441"],text_auto=",.0f")
        fig.update_layout(showlegend=False,height=320,plot_bgcolor="white",paper_bgcolor="white")
        st.plotly_chart(fig,use_container_width=True)
        st.caption(f"Proyección desde el último año de datos ({YEAR}) hasta {int(target_budget_year)}. Los presupuestos futuros se calculan aplicando la tasa anual elegida; los residuos suman las proyecciones por distrito.")
    with tab_control:
        st.subheader("C. CONTROL DEL PRONÓSTICO — ¿Qué decisiones pueden cerrar la brecha?")
        st.write("Compara el escenario base con una intervención que combina prevención de residuos y ajustes de presupuesto.")
        intervention_reduction=st.slider("Reducción de residuos por prevención (%)",0,40,10,1,key="budget_prevention")/100
        intervention_budget_growth=st.slider("Crecimiento anual del presupuesto con intervención (%)",-10,25,6,1,key="budget_intervention_growth")/100
        intervention_recovery=st.slider("Meta de valorización con intervención (%)",1,60,25,1,key="budget_intervention_recovery")/100
        controlled_waste=projected_waste*(1-intervention_reduction)
        controlled_budget=current_budget*((1+intervention_budget_growth)**budget_horizon)
        controlled_need=controlled_waste*intervention_recovery*projected_cost
        controlled_gap=controlled_budget-controlled_need
        left,right=st.columns(2)
        with left:
            st.markdown("<div class='card'><h3>Escenario base</h3><p>Residuos: <b>{:,.1f} t</b></p><p>Presupuesto: <b>S/ {:,.0f}</b></p><p>Necesidad: <b>S/ {:,.0f}</b></p><p>Brecha: <b>S/ {:,.0f}</b></p></div>".format(projected_waste,projected_budget,projected_need,projected_gap),unsafe_allow_html=True)
        with right:
            st.markdown("<div class='card'><h3>Escenario con intervención</h3><p>Residuos: <b>{:,.1f} t</b></p><p>Presupuesto: <b>S/ {:,.0f}</b></p><p>Necesidad: <b>S/ {:,.0f}</b></p><p>Brecha: <b>S/ {:,.0f}</b></p></div>".format(controlled_waste,controlled_budget,controlled_need,controlled_gap),unsafe_allow_html=True)
        if controlled_gap < 0:
            st.warning(f"El escenario de intervención todavía presenta una brecha estimada de S/ {abs(controlled_gap):,.0f}. Revisa la meta, los costos, la prevención o el crecimiento presupuestario.")
        else:
            st.success(f"El escenario de intervención cubriría la necesidad estimada y dejaría un margen de S/ {controlled_gap:,.0f}, bajo los supuestos ingresados.")
        comparison=pd.DataFrame({"Escenario":["Base","Con intervención"],"Presupuesto":[projected_budget,controlled_budget],"Necesidad":[projected_need,controlled_need]})
        melted=comparison.melt(id_vars="Escenario",var_name="Concepto",value_name="Soles")
        fig=px.bar(melted,x="Escenario",y="Soles",color="Concepto",barmode="group",color_discrete_sequence=["#17694e","#d9a441"],text_auto=",.0f")
        fig.update_layout(height=340,plot_bgcolor="white",paper_bgcolor="white")
        st.plotly_chart(fig,use_container_width=True)
        st.caption("La simulación compara decisiones hipotéticas; no predice asignaciones oficiales ni sustituye el presupuesto institucional.")
    with st.expander("Metodología y supuestos del simulador"):
        st.markdown("- **Diagnóstico:** estima una necesidad de referencia con la generación del último año, una meta de valorización y costos unitarios ingresados por el usuario.\\n- **Pronóstico:** proyecta generación por distrito mediante tendencia lineal robusta y aplica tasas supuestas de crecimiento presupuestario e inflación de costos.\\n- **Control:** compara el escenario base con uno que incorpora prevención, crecimiento presupuestario y una meta de valorización distinta.\\n- **Límites:** no hay serie histórica oficial de presupuesto, costos operativos desagregados ni capacidad instalada por distrito en los archivos entregados. Las cifras son escenarios, no hechos observados.")
elif page == "Aprende a interpretar":
    st.markdown("<div class='section-kicker'>Recorrido guiado</div>",unsafe_allow_html=True)
    st.header("Aprende a interpretar ECOHUAMANGA")
    st.write("No necesitas ser especialista. Esta guía explica los términos como si estuviéramos leyendo juntos un mapa y una tabla.")
    lessons = [
        ("¿Qué estoy viendo?","Estás viendo información histórica organizada por distrito. Los gráficos comparan cantidades o indicadores calculados a partir de los archivos CSV incluidos en esta demo."),
        ("¿Qué es generación?","Es la cantidad de residuos municipales producidos en un periodo. Se expresa en toneladas por año. Imagina cuántos camiones de residuos se necesitarían para transportar esa cantidad durante un año."),
        ("¿Qué es potencial orgánico?","Es una estimación de la parte de los residuos que podría ser orgánica, como restos de comida, cáscaras o residuos de jardín. No significa que todo ese material haya sido separado o recuperado realmente."),
        ("¿Qué es potencial reciclable?","Es una estimación de materiales que podrían aprovecharse, como papel, cartón, vidrio y ciertos plásticos o metales. Es potencial estimado, no reciclaje efectivamente realizado."),
        ("¿Qué es el índice de prioridad?","Es un indicador compuesto para ordenar distritos. En esta versión combina 60% participación en generación, 20% participación en población y 20% participación en potencial orgánico y reciclable estimado. Un valor mayor indica mayor peso relativo dentro de esta fórmula, no una urgencia oficial."),
        ("¿Para qué sirve el análisis territorial?","Sirve para observar diferencias entre distritos, comparar indicadores con una misma regla y detectar dónde se concentran la población o los residuos. Ayuda a formular preguntas y orientar estudios más detallados."),
        ("¿Qué es el criterio de comparación?","Es el indicador que eliges para ordenar los distritos: generación, población, potencial orgánico, potencial reciclable o índice compuesto. Cambiar el criterio cambia la perspectiva del análisis."),
        ("¿Qué puedo hacer con el simulador?","Puedes ingresar un presupuesto hipotético, poner un límite por distrito, cambiar la proporción destinada a orgánicos y modificar los costos supuestos. Luego observas cuánto asignaría el modelo bajo esas reglas."),
        ("¿Qué es máximo por distrito?","Es el límite que impide que un distrito reciba más de un porcentaje determinado del presupuesto total. Si eliges 20%, ningún distrito puede superar ese tope en la simulación."),
        ("¿Qué es proporción para orgánicos?","Es el porcentaje objetivo del presupuesto de cada distrito que se intenta destinar al tratamiento o aprovechamiento de residuos orgánicos."),
        ("¿Qué es costo supuesto por tonelada orgánica?","Es el costo hipotético de tratar o valorizar una tonelada de residuos orgánicos. Por ejemplo, S/ 250 significa que el simulador usa ese monto como supuesto por cada tonelada."),
        ("¿Qué es costo supuesto por tonelada reciclable?","Es el costo hipotético por tonelada de materiales reciclables. No es una cotización oficial: sirve para probar cómo cambia el escenario cuando el costo sube o baja.")]
    for title,body in lessons:
        with st.expander(title): st.write(body)
    st.markdown("<div class='good'><b>Regla para recordar:</b> un dato observado, un cálculo y un supuesto no son lo mismo. La plataforma debe mostrar siempre cuál de los tres estás mirando.</div>",unsafe_allow_html=True)

else:
    st.markdown("<div class='section-kicker'>Transparencia y reproducibilidad</div>",unsafe_allow_html=True)
    st.header("Metodología, fuentes y descarga de datos")
    st.write("Aquí puedes revisar y descargar los archivos que alimentan la demostración. Los CSV originales se ofrecen sin alterar para que el docente pueda inspeccionarlos.")
    st.subheader("Archivos de datos disponibles")
    files=[("Generación municipal 2014–2024","data/generacion_residuos_2014_2024.csv","Archivo histórico de generación municipal y población por UBIGEO y periodo."),("Composición de residuos 2019–2024","data/composicion_residuos_2019_2024.csv","Archivo histórico de composición de residuos por material, UBIGEO y periodo.")]
    for title,rel,desc in files:
        relative_path = Path(rel)
        candidates = [ROOT / relative_path, DATA / relative_path.name]
        data_path = next((candidate for candidate in candidates if candidate.is_file()), None)
        st.markdown(f"**{title}**  \\n{desc}")
        if data_path is None:
            st.error(f"No se encontró el archivo de datos: {relative_path.name}. Verifica que la carpeta `data/` esté incluida en el repositorio.")
        else:
            st.download_button(
                f"⬇ Descargar {data_path.name}",
                data=data_path.read_bytes(),
                file_name=data_path.name,
                mime="text/csv",
                key=f"download_{data_path.name}"
            )
    st.subheader("Dataset derivado para el análisis")
    st.write("Este archivo contiene los 16 distritos del año de referencia y los indicadores calculados por ECOHUAMANGA. Los potenciales y el índice están identificados como estimaciones o cálculos.")
    st.download_button("⬇ Descargar indicadores de los 16 distritos (CSV)",indicators.to_csv(index=False).encode("utf-8-sig"),"ecohuamanga_indicadores_16_distritos.csv","text/csv")
    st.subheader("Cómo se calculan los indicadores")
    st.markdown("- **Generación:** valor `QRESIDUOS_MUN` del año más reciente disponible en el CSV de generación, filtrado a los 16 UBIGEO aprobados.\n- **Perfil orgánico y reciclable:** suma de registros de composición 2019–2023 por distrito; se calcula la proporción respecto de `QRESIDUOS_DOM`.\n- **Potenciales:** las proporciones históricas se aplican a la generación municipal del último año disponible. Son estimaciones, no pesajes directos de cada material en el año de referencia.\n- **Índice:** 60% participación distrital en generación + 20% participación poblacional + 20% participación en potencial total estimado (orgánico + reciclable).")
    st.subheader("Cobertura y controles")
    a,b,c=st.columns(3); a.metric("Año de generación",str(YEAR)); b.metric("UBIGEO validados",str(df.UBIGEO.nunique())); c.metric("Filas de generación Huamanga",f"{len(gen_raw):,}")
    st.write(f"Filas de composición de Huamanga incluidas en el archivo: **{len(comp_raw):,}**. Para calcular perfiles, la demo usa los años 2019–2023 y el catálogo aprobado de 16 códigos.")
    st.markdown("<div class='callout'><b>Límites documentales:</b> el paquete conserva los archivos CSV recibidos y sus nombres originales. No se inventan URLs, fechas de edición ni metadatos editoriales que no estén demostrados por los archivos. La aprobación del catálogo UBIGEO y sus limitaciones documentales se mantienen como parte del contexto del proyecto.</div>",unsafe_allow_html=True)
    st.subheader("Uso correcto")
    st.write("Esta demo es para exposición académica, aprendizaje y exploración de escenarios. No incorpora autenticación ciudadana, reportes municipales reales, rutas operativas, integración activa con Supabase ni autorización de gasto. No debe utilizarse para decisiones oficiales sin validación de fuentes, metodología, costos y responsables competentes.")


# Persistent footer: visual identity and honest demo scope.
st.markdown("""
<div style="margin-top:42px;padding:20px 22px;border-radius:20px;background:linear-gradient(100deg,#104b3b,#167957);color:#eafff0">
  <div style="font-family:Outfit,sans-serif;font-size:1.12rem;font-weight:900;color:white">🌿 ECOHUAMANGA 4.0</div>
  <div style="margin-top:5px;font-size:.92rem">Datos para comprender el territorio · Escenarios para pensar el futuro</div>
  <div style="margin-top:10px;font-size:.78rem;color:#c9ead7">Demo académica · Datos históricos hasta 2024 · Las proyecciones y simulaciones dependen de supuestos y no constituyen decisiones oficiales.</div>
</div>
""", unsafe_allow_html=True)
