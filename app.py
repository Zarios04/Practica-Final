
import streamlit as st
import streamlit.components.v1 as components

# ── 1. CONFIGURACIÓN DE LA PÁGINA ─────────────────────────────────────────────
st.set_page_config(
    page_title="Guerra Comercial y TRM Colombiana",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ── 2. CSS EXTERNO ─────────────────────────────────────────────────────────────
@st.cache_data
def cargar_css(nombre_archivo):
    with open(nombre_archivo, encoding="utf-8") as f:
        return f.read()

css = cargar_css("style.css")
st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# PORTADA
# ══════════════════════════════════════════════════════════════════════════════
st.markdown("""
<div class="hero-section">
    <div class="hero-eyebrow">Análisis macroeconómico · 2018 – 2026</div>
    <h1 class="main-title">El Efecto Dominó</h1>
    <p class="hero-subtitle">Cómo la guerra comercial entre EE.UU. y Paises como China y Iran<br>llegó al bolsillo colombiano</p>
    <div class="hero-divider"></div>
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns([3, 2], gap="large")
with col1:
    st.markdown("""
    <p class="story-text lead-text">
        ¿Qué mueve realmente el precio del dólar en Colombia? Este análisis recorre
        77 meses de datos macroeconómicos para rastrear el camino que sigue una decisión
        arancelaria en Washington hasta convertirse en pesos colombianos más caros en Bogotá.
    </p>
    """, unsafe_allow_html=True)
with col2:
    st.image("Imagen1.jpg", use_container_width=True)


# ══════════════════════════════════════════════════════════════════════════════
# CAPÍTULO 1 — EL ESCENARIO
# ══════════════════════════════════════════════════════════════════════════════
st.markdown("""
<div class="chapter-header">
    <span class="chapter-number">01</span>
    <h2 class="chapter-title">El escenario de tensiones globales</h2>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<p class="story-text">
    Cuando las grandes potencias mundiales entran en disputas arancelarias, los mercados
    emergentes suelen ser los primeros en absorber el impacto. En el caso de Colombia,
    cada anuncio de Washington puede traducirse en fluctuaciones inmediatas sobre el valor
    del peso. Entre 2018 y 2026, se registraron <strong>21 eventos arancelarios</strong>
    que escalaron la tensión comercial hasta niveles históricos — culminando con una tarifa
    del <strong>145% sobre productos chinos</strong> en abril de 2025.
</p>
""", unsafe_allow_html=True)

components.iframe("https://datawrapper.dwcdn.net/yme5T/1/", height=450, scrolling=False)

st.markdown("""
<p class="story-text">
    Pero ¿realmente la guerra arancelaria afectó la TRM de Colombia de forma directa?
    ¿O existen otros factores, igual o más influyentes, que determinan el valor de nuestra moneda?
</p>
""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# CAPÍTULO 2 — COMPORTAMIENTO DE LA TRM
# ══════════════════════════════════════════════════════════════════════════════
st.markdown("""
<div class="chapter-header">
    <span class="chapter-number">02</span>
    <h2 class="chapter-title">¿Cómo se comportó la TRM?</h2>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<p class="story-text">
    Antes de hablar de causas, es necesario ver el comportamiento de la Tasa Representativa
    del Mercado a lo largo del tiempo. La TRM no es una línea plana: registra aceleraciones,
    caídas y períodos de relativa estabilidad que coinciden con eventos globales específicos.
</p>
""", unsafe_allow_html=True)

components.iframe("https://datawrapper.dwcdn.net/1NLge/1/", height=450, scrolling=False)

col1, col2 = st.columns([3, 2], gap="large")
with col1:
    st.image("Imagen2.png", use_container_width=True)
with col2:
    st.markdown("""
    <div class="callout-box">
        <div class="callout-icon">⚖️</div>
        <p class="callout-label">Resultado de la prueba de hipótesis</p>
        <p class="callout-text">
            Con un <strong>95% de confianza</strong>, los datos demuestran que las sanciones
            arancelarias impuestas por EE.UU. a China <strong>no tienen el poder de alterar
            de forma directa e independiente</strong> la media mensual de la TRM colombiana.
        </p>
        <div class="callout-stat">p-valor = 0.0885</div>
        <p class="callout-stat-label">Prueba U de Mann-Whitney · No se rechaza H₀</p>
    </div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# CAPÍTULO 3 — LOS PUENTES OCULTOS
# ══════════════════════════════════════════════════════════════════════════════
st.markdown("""
<div class="chapter-header">
    <span class="chapter-number">03</span>
    <h2 class="chapter-title">¿Entonces, qué mueve realmente la TRM?</h2>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="pull-quote">
    "Los aranceles no viajan en contenedores. Viajan en el índice del dólar (DXY)
    y en el precio del petróleo. Cuando EE.UU. endurece su política comercial,
    los inversores globales huyen hacia el dólar como activo refugio — el DXY sube,
    y todas las monedas emergentes, incluido el peso colombiano, se debilitan."
</div>
""", unsafe_allow_html=True)

# — 3A. DXY vs TRM ————————————————————————————————————————————————————————————
st.markdown("""
<h3 class="section-title">La influencia del poder del dólar</h3>
""", unsafe_allow_html=True)

col1, col2 = st.columns([3, 2], gap="large")
with col1:
    components.iframe("https://datawrapper.dwcdn.net/c32JI/1/", height=450, scrolling=False)
with col2:
    st.markdown("""
    <div class="callout-box">
        <div class="callout-icon">📈</div>
        <p class="callout-label">Correlación positiva</p>
        <p class="callout-text">
            Cuando el índice del dólar (DXY) sube, el valor del dólar en pesos colombianos
            sube proporcionalmente. Esto evidencia la <strong>fuerte dependencia de la TRM
            frente a la fortaleza global de la divisa estadounidense</strong>, independiente
            de lo que ocurra en el mercado interno colombiano.
        </p>
        <div class="callout-stat">R² = 0.55</div>
        <p class="callout-stat-label">DXY y WTI explican el 55% de la varianza mensual de la TRM</p>
    </div>
    """, unsafe_allow_html=True)

# — 3B. WTI vs TRM ————————————————————————————————————————————————————————————
st.markdown("""
<h3 class="section-title">El choque del petróleo en la TRM</h3>
""", unsafe_allow_html=True)

components.iframe("https://datawrapper.dwcdn.net/6ImV4/2/", height=450, scrolling=False)

st.markdown("""
<div class="insight-bar">
    <span class="insight-icon">🛢️</span>
    <p>
        <strong>Correlación inversa:</strong> cuando el precio del petróleo sube, el valor
        del dólar en pesos colombianos tiende a bajar. Colombia es exportadora neta de crudo;
        mayores precios del petróleo generan más divisas y fortalecen el peso.
    </p>
</div>
""", unsafe_allow_html=True)

# — 3C. K-Means ———————————————————————————————————————————————————————————————
st.markdown("""
<h3 class="section-title">Los tres regímenes cambiarios de Colombia</h3>
""", unsafe_allow_html=True)

components.iframe("https://datawrapper.dwcdn.net/n1oa6/1/", height=450, scrolling=False)

st.markdown("""
<p class="story-text">
    Para comprender a fondo cómo reacciona la TRM a las tensiones globales, no basta
    con observar la tendencia lineal. Aplicando un modelo de <strong>agrupamiento K-Means</strong>
    sobre 77 meses de datos, identificamos que el mercado cambiario colombiano opera bajo
    tres "regímenes" distintos según las condiciones del petróleo y del dólar:
    períodos de <strong>estabilidad cambiaria</strong>, de <strong>devaluación atípica</strong>
    y de <strong>comportamiento habitual de mercado</strong>.
</p>
""", unsafe_allow_html=True)

# — 3D. IPP ————————————————————————————————————————————————————————————————————
st.markdown("""
<h3 class="section-title">La presión no se quedó en el tipo de cambio</h3>
""", unsafe_allow_html=True)

components.iframe("https://datawrapper.dwcdn.net/z0Swe/1/", height=450, scrolling=False)

st.markdown("""
<div class="callout-box">
    <div class="callout-icon">🏭</div>
    <p class="callout-label">Del mercado a la fábrica</p>
    <p class="callout-text">
        La volatilidad del dólar no se queda en las pantallas de Wall Street: aterriza
        directamente en las fábricas colombianas. Al analizar el <strong>Índice de Precios
        al Productor (IPP)</strong>, es evidente que los choques globales encarecen de forma
        agresiva los insumos importados. Aunque los exportadores reciben más ingresos en pesos,
        la compresión de los márgenes de producción genera un efecto inflacionario en cadena
        para toda la economía local. El IPP importado pasó de <strong>121.7 a 174.3</strong>
        — un encarecimiento del 43% en pesos colombianos.
    </p>
</div>
""", unsafe_allow_html=True)

# — 3E. ITCR ——————————————————————————————————————————————————————————————————
st.markdown("""
<h3 class="section-title">El poder adquisitivo real</h3>
""", unsafe_allow_html=True)

st.markdown("""
<p class="story-text">
    Mirar únicamente la TRM puede ser engañoso, porque no contempla el efecto de la inflación.
    Para entender el impacto real de las tensiones comerciales, analizamos el
    <strong>Índice de Tipo de Cambio Real (ITCR)</strong>, que evalúa el verdadero poder
    adquisitivo del peso colombiano frente a nuestros principales socios comerciales.
</p>
""", unsafe_allow_html=True)

components.iframe("https://datawrapper.dwcdn.net/GXBLi/1/", height=450, scrolling=False)

st.markdown("""
<div class="insight-bar">
    <span class="insight-icon">💡</span>
    <p>
        <strong>El costo de la "competitividad":</strong> los picos en el ITCR revelan
        una depreciación real del peso. Aunque esto hace que las exportaciones colombianas
        resulten más atractivas en el exterior, encarece de forma agresiva la importación
        de bienes de capital y tecnología, limitando la capacidad de innovación y el
        desarrollo productivo interno.
    </p>
</div>
""", unsafe_allow_html=True)

# CONCLUSIÓN
st.markdown("""
<div class="chapter-header">
    <span class="chapter-number">04</span>
    <h2 class="chapter-title">Conclusión: el impacto es indirecto — pero real</h2>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<p class="story-text">
    Las sanciones arancelarias entre EE.UU. y China no golpean directamente a Colombia.
    Lo que nos afecta es su <strong>onda expansiva</strong>: los precios de las materias primas,
    la especulación financiera, la fortaleza global del dólar y el costo de los insumos importados
    presionan la TRM hacia arriba o hacia abajo. Y ese movimiento no se detiene en el tipo de cambio:
    se traslada a las fábricas, a los precios al consumidor y, finalmente, al poder adquisitivo real
    de todos los colombianos.
</p>
<p class="story-text">
    El efecto dominó existe. Pero las fichas no caen en línea recta desde Washington hasta Bogotá:
    caen primero en los mercados globales, luego en el dólar, luego en el petróleo,
    y solo entonces tocan el bolsillo colombiano.
</p>
""", unsafe_allow_html=True)

st.markdown("""
<div class="conclusion-banner">
    <div class="conclusion-flow">
        <span class="flow-item">Aranceles EE.UU.</span>
        <span class="flow-arrow">→</span>
        <span class="flow-item">DXY sube</span>
        <span class="flow-arrow">→</span>
        <span class="flow-item">WTI se ajusta</span>
        <span class="flow-arrow">→</span>
        <span class="flow-item">TRM sube</span>
        <span class="flow-arrow">→</span>
        <span class="flow-item">IPP sube</span>
        <span class="flow-arrow">→</span>
        <span class="flow-item">Bolsillo colombiano</span>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="footer-note">
    Análisis basado en datos del Banco de la República de Colombia, FMI y fuentes públicas de mercado.
    Período de análisis: enero 2020 – mayo 2026 · 77 meses de datos mensuales.
</div>
""", unsafe_allow_html=True)