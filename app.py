import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Dashboard Monitoring Tempat Sampah",
    page_icon="🌿",
    layout="wide"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');

/* === PAKSA SEMUA TEKS HITAM === */
html, body,
* ,
*::before,
*::after {
    font-family: 'Poppins', sans-serif !important;
    color: #1a1a1a !important;
}

/* Background */
.stApp {
    background: linear-gradient(135deg, #e8f4fd 0%, #fce4ec 50%, #e3f2fd 100%) !important;
    min-height: 100vh;
}

.block-container {
    padding-top: 1.5rem !important;
    padding-bottom: 2rem !important;
}

/* Header utama */
.main-header {
    background: linear-gradient(135deg, #90caf9, #f48fb1);
    border-radius: 20px;
    padding: 2rem 2.5rem;
    margin-bottom: 2rem;
    text-align: center;
    box-shadow: 0 8px 32px rgba(144, 202, 249, 0.3);
}
.main-header h1 {
    color: #1a1a1a !important;
    font-size: 1.8rem !important;
    font-weight: 700 !important;
    margin: 0;
}
.main-header p {
    color: #2d2d2d !important;
    margin: 0.5rem 0 0;
    font-size: 0.9rem;
}

/* Section title */
.section-title {
    font-size: 1.1rem !important;
    font-weight: 600 !important;
    color: #1a1a1a !important;
    margin: 1.8rem 0 0.8rem;
    padding-bottom: 0.4rem;
    border-bottom: 2px solid;
    border-image: linear-gradient(90deg, #90caf9, #f48fb1) 1;
}

/* Metric */
[data-testid="metric-container"] {
    background: rgba(255, 255, 255, 0.85) !important;
    border-radius: 16px !important;
    padding: 1.2rem 1.5rem !important;
    border: 1px solid rgba(144, 202, 249, 0.35) !important;
    box-shadow: 0 2px 12px rgba(144, 202, 249, 0.12) !important;
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}
[data-testid="metric-container"]:hover {
    transform: translateY(-3px);
    box-shadow: 0 8px 24px rgba(144, 202, 249, 0.25) !important;
}
[data-testid="metric-container"] label,
[data-testid="metric-container"] [data-testid="stMetricLabel"],
[data-testid="metric-container"] [data-testid="stMetricLabel"] p,
[data-testid="metric-container"] [data-testid="stMetricLabel"] span {
    color: #555555 !important;
    font-weight: 600 !important;
    font-size: 0.82rem !important;
}
[data-testid="metric-container"] [data-testid="stMetricValue"],
[data-testid="metric-container"] [data-testid="stMetricValue"] div {
    color: #1a1a1a !important;
    font-size: 1.8rem !important;
    font-weight: 700 !important;
}

/* Dataframe teks */
[data-testid="stDataFrame"] * {
    color: #1a1a1a !important;
}

/* Alert teks */
[data-testid="stAlert"] *,
[data-testid="stAlert"] p,
[data-testid="stAlert"] span {
    color: #1a1a1a !important;
}
[data-testid="stAlert"] {
    border-radius: 14px !important;
    font-weight: 500 !important;
}

/* Selectbox */
[data-testid="stSelectbox"] * {
    color: #1a1a1a !important;
}
[data-testid="stSelectbox"] > div > div {
    border-radius: 12px !important;
    border: 1.5px solid rgba(144, 202, 249, 0.5) !important;
    background: rgba(255,255,255,0.9) !important;
}

/* Markdown bold */
.stMarkdown p, .stMarkdown span, .stMarkdown strong {
    color: #1a1a1a !important;
}

/* Divider */
.divider {
    height: 2px;
    background: linear-gradient(90deg, transparent, #90caf9, #f48fb1, transparent);
    border: none;
    margin: 2rem 0;
    border-radius: 2px;
}

/* Footer */
.footer {
    text-align: center;
    padding: 1.5rem;
    font-size: 0.82rem;
    margin-top: 1.5rem;
}
.footer p, .footer span {
    color: #777777 !important;
}

/* Hapus border putih aneh */
[data-testid="stVerticalBlockBorderWrapper"] {
    border: none !important;
    box-shadow: none !important;
    background: transparent !important;
    padding: 0 !important;
}
</style>
""", unsafe_allow_html=True)

# =====================================
# HEADER
# =====================================
st.markdown("""
<div class="main-header">
    <h1>Dashboard Monitoring Suhu Tempat Penampungan Sampah</h1>
    <p>Sistem Monitoring IoT Real-time — Internet of Things</p>
</div>
""", unsafe_allow_html=True)

# =====================================
# BAGIAN 1 : DATA MQTT REALTIME
# =====================================
try:
    df = pd.read_csv("data_sampah.csv")

    st.markdown('<div class="section-title">📡 Monitoring IoT Realtime</div>', unsafe_allow_html=True)
    st.markdown("**Data MQTT Terbaru**")
    st.dataframe(df.tail(10), use_container_width=True)

    suhu = df[df["Topik"] == "iot/sampah/suhu"].copy()
    kelembaban = df[df["Topik"] == "iot/sampah/kelembaban"].copy()
    status = df[df["Topik"] == "iot/sampah/status"].copy()

    if not suhu.empty:
        suhu["Nilai"] = pd.to_numeric(suhu["Nilai"], errors="coerce")
    if not kelembaban.empty:
        kelembaban["Nilai"] = pd.to_numeric(kelembaban["Nilai"], errors="coerce")

    # METRIC
    st.markdown('<div class="section-title">📊 Data Terkini</div>', unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)
    if not suhu.empty:
        col1.metric("🌡️ Suhu Terakhir", f"{suhu.iloc[-1]['Nilai']} °C")
    if not kelembaban.empty:
        col2.metric("💧 Kelembaban Terakhir", f"{kelembaban.iloc[-1]['Nilai']} %")
    if not status.empty:
        col3.metric("🚨 Status", status.iloc[-1]["Nilai"])

    # STATUS
    st.markdown('<div class="section-title">⚠️ Status Monitoring</div>', unsafe_allow_html=True)
    if not status.empty:
        status_terakhir = status.iloc[-1]["Nilai"]
        if status_terakhir == "AMAN":
            st.success("✅ Kondisi Tempat Sampah AMAN")
        elif status_terakhir == "WASPADA":
            st.warning("⚠️ Kondisi Tempat Sampah WASPADA")
        elif status_terakhir == "BAHAYA":
            st.error("🚨 Kondisi Tempat Sampah BAHAYA")

    # GRAFIK SUHU
    st.markdown('<div class="section-title">📈 Grafik Suhu Realtime</div>', unsafe_allow_html=True)
    if not suhu.empty:
        fig1 = px.line(suhu, x="Waktu", y="Nilai", markers=True,
            title="Grafik Suhu", color_discrete_sequence=["#f48fb1"])
        fig1.update_layout(
            plot_bgcolor="rgba(255,255,255,0.85)",
            paper_bgcolor="rgba(0,0,0,0)",
            font=dict(family="Poppins", color="#1a1a1a"),
            title_font=dict(size=15, color="#1a1a1a"),
            margin=dict(t=40, b=20, l=10, r=10),
        )
        fig1.update_traces(line=dict(width=2.5), marker=dict(size=7))
        st.plotly_chart(fig1, use_container_width=True)

    # STATISTIK SUHU
    st.markdown('<div class="section-title">📋 Statistik Suhu</div>', unsafe_allow_html=True)
    if not suhu.empty:
        s1, s2, s3 = st.columns(3)
        s1.metric("🔺 Maksimum", f"{suhu['Nilai'].max():.2f} °C")
        s2.metric("🔻 Minimum", f"{suhu['Nilai'].min():.2f} °C")
        s3.metric("📏 Rata-rata", f"{suhu['Nilai'].mean():.2f} °C")

    # GRAFIK KELEMBABAN
    st.markdown('<div class="section-title">💧 Grafik Kelembaban Realtime</div>', unsafe_allow_html=True)
    if not kelembaban.empty:
        fig2 = px.line(kelembaban, x="Waktu", y="Nilai", markers=True,
            title="Grafik Kelembaban", color_discrete_sequence=["#90caf9"])
        fig2.update_layout(
            plot_bgcolor="rgba(255,255,255,0.85)",
            paper_bgcolor="rgba(0,0,0,0)",
            font=dict(family="Poppins", color="#1a1a1a"),
            title_font=dict(size=15, color="#1a1a1a"),
            margin=dict(t=40, b=20, l=10, r=10),
        )
        fig2.update_traces(line=dict(width=2.5), marker=dict(size=7))
        st.plotly_chart(fig2, use_container_width=True)

except FileNotFoundError:
    st.error("❌ File data_sampah.csv belum ditemukan")

# =====================================
# BAGIAN 2 : DATASET AIR QUALITY UCI
# =====================================
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
st.markdown('<div class="section-title">🌍 Dataset Air Quality UCI</div>', unsafe_allow_html=True)

try:
    air = pd.read_csv("AirQualityUCI.csv", sep=";")

    st.markdown("**5 Data Pertama Dataset**")
    st.dataframe(air.head(), use_container_width=True)

    ci1, ci2 = st.columns(2)
    ci1.metric("📋 Jumlah Baris", air.shape[0])
    ci2.metric("📋 Jumlah Kolom", air.shape[1])

    st.markdown('<div class="section-title">🔎 Analisis Parameter Kualitas Udara</div>', unsafe_allow_html=True)

    kolom_numerik = []
    for col in air.columns:
        try:
            air[col] = pd.to_numeric(
                air[col].astype(str).str.replace(",", "."), errors="coerce")
            if air[col].notna().sum() > 0:
                kolom_numerik.append(col)
        except:
            pass

    if len(kolom_numerik) > 0:
        parameter = st.selectbox("Pilih Parameter", kolom_numerik)
        fig3 = px.histogram(air, x=parameter,
            title=f"Distribusi {parameter}",
            color_discrete_sequence=["#ce93d8"])
        fig3.update_layout(
            plot_bgcolor="rgba(255,255,255,0.85)",
            paper_bgcolor="rgba(0,0,0,0)",
            font=dict(family="Poppins", color="#1a1a1a"),
            title_font=dict(size=15, color="#1a1a1a"),
            margin=dict(t=40, b=20, l=10, r=10),
        )
        st.plotly_chart(fig3, use_container_width=True)

        st.markdown("**Statistik Parameter**")
        st.dataframe(air[[parameter]].describe(), use_container_width=True)

except FileNotFoundError:
    st.warning("⚠️ File AirQualityUCI.csv belum ditemukan.")

# FOOTER
st.markdown("""
<div class="footer">
    <p>Dashboard Monitoring IoT — Reva Riyantika (237006037) · Internet of Things</p>
</div>
""", unsafe_allow_html=True)
