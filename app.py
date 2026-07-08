import streamlit as st
import pandas as pd
import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.data_generator import generate_saudi_regions_data, get_risk_level, get_irrigation_recommendation
from src.predictor import train_yield_model, predict_next_year, train_water_stress_model
from src.visualizer import plot_yield_trend, plot_water_stress_map, plot_groundwater_trend, plot_crop_comparison

st.set_page_config(
    page_title="Rased — راصد",
    page_icon="assets/rased.png",
    layout="wide"
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700;800&display=swap');
    * { font-family: 'Inter', sans-serif !important; }

    .stApp { background: #F4F8FF; }

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1B4F8A 0%, #0D3060 100%) !important;
    }

    [data-testid="stSidebar"] *,
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] span,
    [data-testid="stSidebar"] div,
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] li,
    [data-testid="stSidebar"] small,
    [data-testid="stSidebar"] .stRadio label,
    [data-testid="stSidebar"] .stRadio div,
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
        color: white !important;
    }

    [data-testid="stSidebar"] hr { border-color: rgba(255,255,255,0.2) !important; }

    .main p, .main span, .main div, .main label { color: #1B4F8A; }
    h1, h2, h3, h4 { color: #1B4F8A !important; }
    .stMarkdown p { color: #1B4F8A !important; }

    .top-banner {
        background: linear-gradient(135deg, #1B4F8A 0%, #2E6DB4 60%, #4A9FD4 100%);
        border-radius: 16px;
        padding: 1.5rem 2rem;
        margin-bottom: 1.5rem;
        box-shadow: 0 4px 20px rgba(27,79,138,0.25);
    }
    .top-banner h1,
    .top-banner p,
    .top-banner span,
    .top-banner div { color: white !important; }

    .kpi-card {
        background: white;
        border-radius: 14px;
        padding: 1.2rem 1rem;
        border: 1px solid #D6E8F9;
        box-shadow: 0 2px 10px rgba(27,79,138,0.07);
        transition: transform 0.2s, box-shadow 0.2s;
        margin-bottom: 1rem;
        text-align: center;
    }
    .kpi-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 6px 20px rgba(27,79,138,0.14);
        border-color: #4A9FD4;
    }
    .kpi-value {
        font-size: 2rem;
        font-weight: 800;
        line-height: 1.1;
        margin-bottom: 0.25rem;
    }
    .kpi-label {
        font-size: 0.75rem;
        color: #6B9CC8 !important;
        text-transform: uppercase;
        letter-spacing: 0.6px;
        font-weight: 600;
    }
    .kpi-badge {
        display: inline-block;
        padding: 2px 10px;
        border-radius: 20px;
        font-size: 0.68rem;
        font-weight: 700;
        margin-top: 0.4rem;
    }

    .section-card {
        background: white;
        border-radius: 16px;
        padding: 1.4rem 1.5rem;
        border: 1px solid #D6E8F9;
        box-shadow: 0 2px 10px rgba(27,79,138,0.05);
        margin-bottom: 1.5rem;
    }
    .section-header {
        font-size: 0.95rem;
        font-weight: 700;
        color: #1B4F8A !important;
        margin-bottom: 1rem;
        padding-bottom: 0.5rem;
        border-bottom: 2px solid #E0EEF9;
    }

    .badge-critical { background:#FFE8E8; color:#CC0000 !important; border:1px solid #FF4444; }
    .badge-high     { background:#FFF3E0; color:#CC5500 !important; border:1px solid #FF8C00; }
    .badge-moderate { background:#FFFDE7; color:#996600 !important; border:1px solid #FFD700; }
    .badge-low      { background:#E8F5E9; color:#006400 !important; border:1px solid #00CC44; }

    .risk-alert {
        border-radius: 10px;
        padding: 0.9rem 1.4rem;
        margin: 1rem 0;
        font-weight: 600;
        font-size: 0.9rem;
    }
    .risk-critical { background:#FFE8E8; border-left:5px solid #FF4444; color:#CC0000 !important; }
    .risk-high     { background:#FFF3E0; border-left:5px solid #FF8C00; color:#CC5500 !important; }
    .risk-moderate { background:#FFFDE7; border-left:5px solid #FFD700; color:#996600 !important; }
    .risk-low      { background:#E8F5E9; border-left:5px solid #00CC44; color:#006400 !important; }

    .rec-card {
        background: #F0F7FF;
        border-left: 4px solid #1B4F8A;
        padding: 0.75rem 1rem;
        border-radius: 0 8px 8px 0;
        margin: 0.4rem 0;
        color: #1B4F8A !important;
        font-size: 0.88rem;
        line-height: 1.5;
    }

    div[data-testid="stMetricValue"] { color: #1B4F8A !important; font-weight: 800 !important; }
    div[data-testid="stMetricLabel"] { color: #6B9CC8 !important; font-size: 0.8rem !important; }
    div[data-testid="stMetricDelta"] { color: #2ECC9B !important; }

    .stButton > button {
        background: linear-gradient(135deg, #1B4F8A, #4A9FD4) !important;
        color: white !important;
        border: none !important;
        border-radius: 10px !important;
        font-weight: 700 !important;
        padding: 0.6rem 2.5rem !important;
        box-shadow: 0 4px 12px rgba(27,79,138,0.3) !important;
    }
    .stButton > button:hover {
        transform: translateY(-1px) !important;
        box-shadow: 0 6px 18px rgba(27,79,138,0.4) !important;
    }

    .stTabs [data-baseweb="tab"] { color: #6B9CC8 !important; font-weight: 600; }
    .stTabs [data-baseweb="tab"][aria-selected="true"] { color: #1B4F8A !important; }
    .stTabs [data-baseweb="tab-highlight"] { background-color: #1B4F8A !important; }

    .stSelectbox > div > div { border-color: #4A9FD4 !important; border-radius: 8px !important; }
    .stSelectbox label { color: #1B4F8A !important; font-weight: 600 !important; }
    .stSlider label { color: #1B4F8A !important; font-weight: 600 !important; }

    .stInfo { background: #E8F4FD !important; }
    .stInfo p { color: #1B4F8A !important; }

    .rased-footer {
        text-align: center;
        padding: 1.2rem;
        color: #6B9CC8;
        font-size: 0.78rem;
        border-top: 1px solid #D6E8F9;
        margin-top: 2rem;
    }

    hr { border-color: #D6E8F9 !important; }
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def load_data():
    return generate_saudi_regions_data()

@st.cache_resource
def load_models(df):
    return {
        "wheat":      train_yield_model(df, "yield_wheat_tons"),
        "dates":      train_yield_model(df, "yield_dates_tons"),
        "vegetables": train_yield_model(df, "yield_vegetables_tons"),
        "water":      train_water_stress_model(df),
    }

with st.spinner("Initializing Rased Intelligence Platform..."):
    df      = load_data()
    models  = load_models(df)

regions   = df["region"].unique().tolist()
latest_df = df[df["year"] == df["year"].max()]
avg_stress= latest_df["water_stress_index"].mean()
risk_nat,_= get_risk_level(avg_stress)

# SIDEBAR
with st.sidebar:
    col_logo, col_title = st.columns([1, 2])
    with col_logo:
        st.image("assets/rased.png", width=60)
    with col_title:
        st.markdown("<h2 style='color:white;margin:0;padding-top:8px;'>Rased</h2>", unsafe_allow_html=True)
        st.markdown("<p style='color:#A8D4F5;font-size:0.75rem;margin:0;'>راصد</p>", unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("<p style='color:white;font-size:0.72rem;text-transform:uppercase;letter-spacing:1px;margin-bottom:0.3rem;'>Navigation</p>", unsafe_allow_html=True)

    page = st.radio(
        "",
        ["National Overview", "Region Analysis", "AI Prediction", "Irrigation Advisor"],
        label_visibility="collapsed"
    )

    st.markdown("---")
    st.markdown("<p style='color:white;font-size:0.72rem;text-transform:uppercase;letter-spacing:1px;'>Region Filter</p>", unsafe_allow_html=True)
    selected_region = st.selectbox("", regions, label_visibility="collapsed")

    st.markdown("---")
    st.markdown(f"""
    <div style='background:rgba(255,255,255,0.1);border-radius:10px;padding:1rem;'>
        <p style='color:white;font-size:0.72rem;margin:0;text-transform:uppercase;'>National Status</p>
        <p style='color:white;font-size:1.6rem;font-weight:800;margin:0.2rem 0;'>{avg_stress:.1f}%</p>
        <p style='color:white;font-size:0.78rem;margin:0;'>Avg Water Stress</p>
        <p style='color:#FFD700;font-size:0.85rem;font-weight:700;margin:0.3rem 0 0;'>{risk_nat} Risk</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("<p style='color:white;font-size:0.68rem;text-align:center;'>Vision 2030 Sustainability Initiative</p>", unsafe_allow_html=True)

# TOP BANNER
st.markdown(f"""
<div class='top-banner'>
    <div style='display:flex;justify-content:space-between;align-items:center;'>
        <div>
            <h1 style='color:white;margin:0;font-size:1.7rem;font-weight:800;'>
                Rased Intelligence Platform
            </h1>
            <p style='color:rgba(255,255,255,0.8);margin:0.3rem 0 0;font-size:0.88rem;'>
                Saudi Arabia Water and Food Security Monitor — منصة راصد للذكاء الاصطناعي
            </p>
        </div>
        <div style='text-align:right;'>
            <p style='color:rgba(255,255,255,0.6);margin:0;font-size:0.7rem;text-transform:uppercase;letter-spacing:1px;'>Coverage</p>
            <p style='color:white;font-weight:800;font-size:1.1rem;margin:0;'>10 Regions · 8 Years</p>
            <p style='color:rgba(255,255,255,0.6);margin:0;font-size:0.72rem;'>2018 — 2025</p>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# PAGE 1 — National Overview
if page == "National Overview":
    st.markdown("### National Water and Food Security Overview")

    c1, c2, c3, c4 = st.columns(4)
    kpis = [
        (f"{avg_stress:.1f}%", "Avg Water Stress", "#FF4444", f"badge-{risk_nat.lower()}", risk_nat),
        (f"{latest_df['groundwater_level'].mean():.1f}%", "Avg Groundwater", "#1B4F8A", "badge-low", "National"),
        (f"{latest_df['yield_wheat_tons'].sum():.0f} t", "Total Wheat Yield", "#2ECC9B", "badge-low", "2025"),
        (f"{latest_df['yield_dates_tons'].sum():.0f} t", "Total Dates Yield", "#FF8C00", "badge-high", "2025"),
    ]
    for col, (val, label, color, badge_cls, badge_text) in zip([c1,c2,c3,c4], kpis):
        with col:
            st.markdown(f"""
            <div class='kpi-card'>
                <div class='kpi-value' style='color:{color};'>{val}</div>
                <div class='kpi-label'>{label}</div>
                <span class='kpi-badge {badge_cls}'>{badge_text}</span>
            </div>""", unsafe_allow_html=True)

    st.markdown("<div class='section-card'><div class='section-header'>Water Stress Map — Saudi Arabia</div>", unsafe_allow_html=True)
    st.plotly_chart(plot_water_stress_map(df), use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<div class='section-card'><div class='section-header'>Regional Summary</div>", unsafe_allow_html=True)
    summary = latest_df[["region","water_stress_index","groundwater_level","rainfall_mm","yield_wheat_tons","yield_dates_tons"]].copy()
    summary["Risk"] = summary["water_stress_index"].apply(lambda x: get_risk_level(x)[0])
    summary.columns = ["Region","Water Stress %","Groundwater %","Rainfall mm","Wheat t","Dates t","Risk"]
    st.dataframe(summary.set_index("Region"), use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

# PAGE 2 — Region Analysis
elif page == "Region Analysis":
    st.markdown(f"### Region Deep Dive — {selected_region}")

    rd     = df[df["region"] == selected_region]
    latest = rd.iloc[-1]
    risk,_ = get_risk_level(latest["water_stress_index"])

    c1,c2,c3,c4 = st.columns(4)
    for col,(val,label,clr) in zip([c1,c2,c3,c4],[
        (f"{latest['water_stress_index']:.1f}%", "Water Stress", "#FF4444"),
        (f"{latest['groundwater_level']:.1f}%",  "Groundwater",  "#1B4F8A"),
        (f"{latest['rainfall_mm']:.1f} mm",      "Rainfall",     "#4A9FD4"),
        (f"{latest['temperature_c']:.1f} C",     "Temperature",  "#FF8C00"),
    ]):
        with col:
            st.markdown(f"""
            <div class='kpi-card'>
                <div class='kpi-value' style='color:{clr};'>{val}</div>
                <div class='kpi-label'>{label}</div>
            </div>""", unsafe_allow_html=True)

    st.markdown(f'<div class="risk-alert risk-{risk.lower()}">Risk Level: {risk} — Water stress index is {latest["water_stress_index"]:.1f}% in {selected_region}</div>', unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        st.markdown("<div class='section-card'><div class='section-header'>Crop Yield Trend</div>", unsafe_allow_html=True)
        crop = st.selectbox("Crop", ["yield_wheat_tons","yield_dates_tons","yield_vegetables_tons"],
                            format_func=lambda x: x.replace("yield_","").replace("_tons","").capitalize())
        st.plotly_chart(plot_yield_trend(df, selected_region, crop), use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)
    with c2:
        st.markdown("<div class='section-card'><div class='section-header'>Groundwater vs Water Stress</div>", unsafe_allow_html=True)
        st.plotly_chart(plot_groundwater_trend(df, selected_region), use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<div class='section-card'><div class='section-header'>Crop Yield Comparison — Latest Year</div>", unsafe_allow_html=True)
    st.plotly_chart(plot_crop_comparison(df, selected_region), use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

# PAGE 3 — AI Prediction
elif page == "AI Prediction":
    st.markdown("### AI Yield and Water Stress Prediction")
    st.markdown("<p style='color:#6B9CC8;'>Simulate crop yields and water stress by adjusting environmental parameters. Powered by Random Forest models trained on 10 Saudi regions.</p>", unsafe_allow_html=True)

    st.markdown("<div class='section-card'><div class='section-header'>Environmental Parameters</div>", unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        rainfall     = st.slider("Rainfall (mm)",          0,   500, 150)
        temperature  = st.slider("Temperature (C)",        20,  50,  35)
    with c2:
        groundwater  = st.slider("Groundwater Level (%)",  0,   100, 50)
        soil_quality = st.slider("Soil Quality (0 to 1)",  0.0, 1.0, 0.6)
    st.markdown("</div>", unsafe_allow_html=True)

    if st.button("Run AI Prediction"):
        w_p  = predict_next_year(models["wheat"][0],      rainfall, temperature, groundwater, soil_quality)
        d_p  = predict_next_year(models["dates"][0],      rainfall, temperature, groundwater, soil_quality)
        v_p  = predict_next_year(models["vegetables"][0], rainfall, temperature, groundwater, soil_quality)
        ws_p = predict_next_year(models["water"][0],      rainfall, temperature, groundwater, soil_quality)
        rp,_ = get_risk_level(ws_p)

        st.markdown("<div class='section-card'><div class='section-header'>Prediction Results</div>", unsafe_allow_html=True)
        c1,c2,c3,c4 = st.columns(4)
        for col,(val,label,clr) in zip([c1,c2,c3,c4],[
            (f"{w_p} t",  "Wheat Yield",      "#2ECC9B"),
            (f"{d_p} t",  "Dates Yield",      "#FF8C00"),
            (f"{v_p} t",  "Vegetables Yield", "#4A9FD4"),
            (f"{ws_p}%",  "Water Stress",     "#FF4444"),
        ]):
            with col:
                st.markdown(f"""
                <div class='kpi-card'>
                    <div class='kpi-value' style='color:{clr};'>{val}</div>
                    <div class='kpi-label'>{label}</div>
                </div>""", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("<div class='section-card'><div class='section-header'>Model Performance</div>", unsafe_allow_html=True)
        c1,c2,c3 = st.columns(3)
        with c1: st.info(f"Wheat — R2: {models['wheat'][2]:.3f} | MAE: {models['wheat'][1]:.1f}")
        with c2: st.info(f"Dates — R2: {models['dates'][2]:.3f} | MAE: {models['dates'][1]:.1f}")
        with c3: st.info(f"Water Stress — R2: {models['water'][2]:.3f} | MAE: {models['water'][1]:.1f}")
        st.markdown("</div>", unsafe_allow_html=True)

# PAGE 4 — Irrigation Advisor
elif page == "Irrigation Advisor":
    st.markdown("### Smart Irrigation Advisor")
    st.markdown("<p style='color:#6B9CC8;'>AI-powered recommendations tailored to current water and soil conditions in your selected region.</p>", unsafe_allow_html=True)

    rd2     = df[df["region"] == selected_region]
    latest2 = rd2.iloc[-1]
    risk2,_ = get_risk_level(latest2["water_stress_index"])

    c1,c2,c3 = st.columns(3)
    for col,(val,label,clr) in zip([c1,c2,c3],[
        (f"{latest2['water_stress_index']:.1f}%", "Water Stress Index", "#FF4444"),
        (risk2,                                    "Risk Level",         "#1B4F8A"),
        (f"{latest2['groundwater_level']:.1f}%",  "Groundwater Level",  "#4A9FD4"),
    ]):
        with col:
            st.markdown(f"""
            <div class='kpi-card'>
                <div class='kpi-value' style='color:{clr};'>{val}</div>
                <div class='kpi-label'>{label}</div>
            </div>""", unsafe_allow_html=True)

    st.markdown(f'<div class="risk-alert risk-{risk2.lower()}">Current Status for {selected_region}: {risk2} Risk — Water stress at {latest2["water_stress_index"]:.1f}%</div>', unsafe_allow_html=True)

    st.markdown("<div class='section-card'><div class='section-header'>AI Recommendations</div>", unsafe_allow_html=True)
    for i, rec in enumerate(get_irrigation_recommendation(rd2), 1):
        st.markdown(f'<div class="rec-card"><strong>{i}.</strong> {rec}</div>', unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<div class='section-card'><div class='section-header'>Historical Water Conditions</div>", unsafe_allow_html=True)
    st.plotly_chart(plot_groundwater_trend(df, selected_region), use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

# FOOTER
st.markdown("""
<div class='rased-footer'>
    Rased راصد | Saudi Arabia Water and Food Security Intelligence Platform | Vision 2030 Sustainability Initiative
</div>
""", unsafe_allow_html=True)