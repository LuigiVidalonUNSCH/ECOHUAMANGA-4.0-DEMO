from pathlib import Path
import hashlib
import pandas as pd
import numpy as np
import plotly.express as px
import streamlit as st

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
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
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@500;600;700;800&display=swap');
:root{--forest:#123f35;--green:#167454;--mint:#dff2e9;--lime:#b8dfc8;--ink:#18332d;--muted:#64766f;--paper:#f4f7f3;--orange:#e6a23c}
html,body,[class*="css"]{font-family:'DM Sans',sans-serif;color:var(--ink)}
.stApp{background:var(--paper)}
.block-container{max-width:1500px;padding-top:1.35rem;padding-bottom:3rem;padding-left:clamp(1rem,3vw,3rem);padding-right:clamp(1rem,3vw,3rem)}
[data-testid="stSidebar"]{background:#eaf1eb;border-right:1px solid #d7e4da}
[data-testid="stSidebar"] h1,[data-testid="stSidebar"] h2{font-family:'Manrope',sans-serif;color:var(--forest)}
.hero{background:linear-gradient(118deg,#103d32 0%,#17694e 62%,#25845d 100%);color:#fff;padding:clamp(26px,5vw,58px);border-radius:24px;position:relative;overflow:hidden;margin-bottom:24px;box-shadow:0 14px 38px #103d3220}
.hero:after{content:'♻';position:absolute;right:4%;top:-38px;font-size:clamp(130px,20vw,260px);opacity:.10;line-height:1}
.eyebrow{font-size:.82rem;font-weight:800;letter-spacing:.13em;text-transform:uppercase;color:#bce8d1}
.hero h1{font-family:'Manrope',sans-serif;font-size:clamp(2.5rem,6vw,5rem);line-height:1.02;font-weight:800;color:white;margin:.55rem 0 1rem}
.hero p{font-size:clamp(1.05rem,2vw,1.35rem);max-width:850px;color:#e2f2e9;line-height:1.55}
.hero .hero-foot{margin-top:25px;font-weight:700;letter-spacing:.04em;color:#d0ecdc}
.section-kicker{color:var(--green);font-size:.78rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;margin-bottom:6px}
h1,h2,h3{font-family:'Manrope',sans-serif;color:var(--forest)}
h2{font-size:clamp(1.45rem,3vw,2.1rem)!important}h3{font-size:1.18rem!important}
.card{background:white;border:1px solid #e0e9e1;border-radius:18px;padding:20px 22px;height:100%;box-shadow:0 5px 18px #163e2b08}
.card .icon{font-size:1.65rem}.card h3{margin:.45rem 0}.card p{color:#53675f;line-height:1.55}
.callout{background:#fff5df;border-left:5px solid var(--orange);border-radius:12px;padding:15px 18px;color:#5c4b2e;margin:12px 0 18px}
.good{background:#e5f4eb;border-left:5px solid #27845c;border-radius:12px;padding:14px 18px;color:#214f3c}
div[data-testid="stMetric"]{background:#fff;border:1px solid #e0e9e1;border-radius:16px;padding:17px 19px;box-shadow:0 5px 18px #163e2b08}
div[data-testid="stMetricLabel"]{font-weight:700;color:#53675f}div[data-testid="stMetricValue"]{font-family:'Manrope',sans-serif;color:var(--forest);font-size:clamp(1.5rem,3vw,2.15rem)}
.stButton>button,.stDownloadButton>button{border-radius:12px;min-height:46px;font-weight:700;border:1px solid #cbded1}
.stButton>button[kind="primary"]{background:var(--green);border-color:var(--green)}
[data-testid="stDataFrame"]{border:1px solid #dce8de;border-radius:12px;overflow:hidden}
small,.caption{color:var(--muted)}
@media(max-width:760px){.block-container{padding:1rem .8rem 2rem}.hero{border-radius:17px;padding:25px 21px}.card{padding:17px}.stPlotlyChart{overflow-x:auto}}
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
pages = ["Presentación", "Resumen ejecutivo", "Análisis territorial", "Simulador presupuestario", "Aprende a interpretar", "Metodología y datos"]
default_page = st.session_state.pop("nav_target", "Presentación")
page = st.sidebar.radio("NAVEGACIÓN", pages, index=pages.index(default_page) if default_page in pages else 0)
st.sidebar.divider()
st.sidebar.markdown(f"<div class='good'><b>✓ Base territorial validada</b><br>{len(df)} UBIGEO aprobados · {YEAR}</div>", unsafe_allow_html=True)
st.sidebar.caption("Demo local con archivos CSV. No conecta a Supabase ni representa un sistema municipal operativo.")

# Reusable page banner
st.markdown(f"<div class='hero'><div class='eyebrow'>Ayacucho · Provincia de Huamanga</div><h1>ECOHUAMANGA 4.0</h1><p>Analítica territorial y simulación presupuestaria para explorar alternativas de gestión sostenible de residuos sólidos.</p><div class='hero-foot'>BASE OBSERVADA: {YEAR} &nbsp;·&nbsp; 16 DISTRITOS &nbsp;·&nbsp; DATOS HISTÓRICOS LOCALES</div></div>", unsafe_allow_html=True)

if page == "Presentación":
    st.markdown("<div class='section-kicker'>Bienvenido / bienvenida</div>", unsafe_allow_html=True)
    st.header("Una mirada más clara para decidir mejor sobre los residuos")
    st.write("ECOHUAMANGA organiza información territorial de los 16 distritos de la provincia de Huamanga y permite explorar cómo podrían priorizarse acciones y distribuirse presupuestos bajo distintos supuestos.")
    a,b,c = st.columns(3)
    for col, icon, title, body in [
        (a,"🧭","Conocer el territorio","Comparar población, generación de residuos y potenciales estimados por distrito."),
        (b,"📊","Entender los datos","Visualizar indicadores, fuentes, periodos y límites de la información utilizada."),
        (c,"🧮","Explorar escenarios","Modificar un presupuesto y supuestos de costos para observar una distribución demostrativa.")]:
        with col: st.markdown(f"<div class='card'><div class='icon'>{icon}</div><h3>{title}</h3><p>{body}</p></div>",unsafe_allow_html=True)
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

elif page == "Simulador presupuestario":
    st.markdown("<div class='section-kicker'>Exploración de escenarios</div>",unsafe_allow_html=True)
    st.header("Simulador presupuestario")
    st.write("Prueba cuánto presupuesto tienes y cómo cambian los resultados cuando modificas los topes y costos supuestos.")
    st.markdown("<div class='callout'><b>Antes de empezar:</b> este es un modelo demostrativo de distribución por prioridad y capacidad estimada. No es el motor multiobjetivo definitivo ni una autorización de gasto.</div>",unsafe_allow_html=True)
    c1,c2,c3 = st.columns(3)
    with c1: budget = st.number_input("Presupuesto disponible (S/)",min_value=1000.0,max_value=100000000.0,value=250000.0,step=10000.0,help="Monto total hipotético que deseas explorar.")
    with c2: cap_share = st.slider("Máximo por distrito",5,40,20,1,help="Porcentaje máximo del presupuesto total que puede recibir un solo distrito.")/100
    with c3: organic_share = st.slider("Proporción para orgánicos",10,90,55,5,help="Porcentaje objetivo del presupuesto de cada distrito que se intenta orientar a orgánicos.")/100
    c4,c5 = st.columns(2)
    with c4: cost_org = st.number_input("Costo supuesto por tonelada orgánica (S/)",min_value=1.0,value=250.0,step=10.0,help="Costo hipotético por tratar o valorizar una tonelada de orgánicos.")
    with c5: cost_rec = st.number_input("Costo supuesto por tonelada reciclable (S/)",min_value=1.0,value=450.0,step=10.0,help="Costo hipotético por tratar o valorizar una tonelada de reciclables.")
    st.caption("Capacidad de captura usada por el demo: 20% del potencial orgánico y 15% del potencial reciclable. Son supuestos de demostración, no tasas oficiales observadas.")
    if st.button("▶ Ejecutar simulación",type="primary",use_container_width=True):
        weights = df.INDICE.to_numpy(dtype=float); weights = weights/weights.sum()
        cap_org_t = df.POT_ORG.to_numpy(dtype=float)*.20
        cap_rec_t = df.POT_REC.to_numpy(dtype=float)*.15
        max_spend = np.minimum(budget*cap_share, cap_org_t*cost_org + cap_rec_t*cost_rec)
        alloc = np.zeros(len(df)); remaining = float(budget)
        # Capped weighted water-filling: allocate by priority until budget or district capacities are exhausted.
        for _ in range(100):
            if remaining <= 1e-7: break
            room = np.maximum(0, max_spend-alloc)
            eligible = room > 1e-7
            if not eligible.any(): break
            w = weights*eligible
            if w.sum() <= 0: break
            proposed = remaining*w/w.sum()
            add = np.minimum(room,proposed)
            if add.sum() <= 1e-7: break
            alloc += add; remaining = budget-alloc.sum()
        rows=[]
        for i,r in df.reset_index(drop=True).iterrows():
            spend=float(alloc[i]); org_cap=float(cap_org_t[i]*cost_org); rec_cap=float(cap_rec_t[i]*cost_rec)
            org_spend=min(spend*organic_share,org_cap); rec_spend=min(spend-org_spend,rec_cap)
            rest=max(0,spend-org_spend-rec_spend)
            add_org=min(rest,max(0,org_cap-org_spend)); org_spend+=add_org; rest-=add_org
            add_rec=min(rest,max(0,rec_cap-rec_spend)); rec_spend+=add_rec
            rows.append({"UBIGEO":r.UBIGEO,"Distrito":r.DISTRITO.title(),"Índice":r.INDICE,"Presupuesto (S/)":org_spend+rec_spend,"Orgánicos (t)":org_spend/cost_org,"Reciclables (t)":rec_spend/cost_rec})
        st.session_state["simulation_result"] = pd.DataFrame(rows)
        st.session_state["simulation_budget"] = budget
    if "simulation_result" in st.session_state:
        result=st.session_state["simulation_result"]; spent=result["Presupuesto (S/)"].sum(); recovered=result["Orgánicos (t)"].sum()+result["Reciclables (t)"].sum()
        a,b,c=st.columns(3); a.metric("Presupuesto utilizado",f"S/ {spent:,.2f}"); b.metric("Recuperación estimada",f"{recovered:,.2f} t"); c.metric("Saldo no asignado",f"S/ {max(0,st.session_state['simulation_budget']-spent):,.2f}")
        fig=px.bar(result,x="Distrito",y="Presupuesto (S/)",color="Presupuesto (S/)",color_continuous_scale=["#b8dfc8","#145a43"])
        fig.update_layout(plot_bgcolor="white",paper_bgcolor="white",coloraxis_showscale=False,xaxis_tickangle=-35,height=430)
        st.plotly_chart(fig,use_container_width=True)
        st.dataframe(result,use_container_width=True,hide_index=True)
        st.download_button("⬇ Descargar resultados de esta simulación (CSV)",result.to_csv(index=False).encode("utf-8-sig"),"ecohuamanga_simulacion.csv","text/csv",use_container_width=True)
        st.caption("El resultado depende exclusivamente de los valores que ingresaste y de los supuestos indicados. Un saldo sin asignar puede aparecer cuando se alcanza la capacidad modelada.")
    with st.expander("¿Qué significa cada control?"):
        st.markdown("**Máximo por distrito:** limita qué parte del presupuesto total puede concentrarse en un distrito. **Proporción para orgánicos:** define el porcentaje objetivo que se intenta orientar a residuos orgánicos. **Costo supuesto por tonelada:** es un precio hipotético para convertir dinero en toneladas tratadas o valorizadas; debe reemplazarse por costos documentados antes de cualquier uso real.")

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
        path=ROOT/rel
        st.markdown(f"**{title}**  \n{desc}")
        st.download_button(f"⬇ Descargar {path.name}",path.read_bytes(),path.name,"text/csv",key=path.name)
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
