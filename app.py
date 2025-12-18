import streamlit as st
import pickle
import numpy as np
import pandas as pd
import time

# ---------------- CONFIG ----------------
st.set_page_config(
    page_title="Salary Intelligence AI",
    page_icon="💎",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------- LOAD MODEL ----------------
try:
    model = pickle.load(open("linear_regression_model.pkl", "rb"))
except:
    model = None

# ---------------- ELITE SaaS UI ENGINE (UPDATED) ----------------
st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;600;800&family=Space+Grotesk:wght@500;700&display=swap');

        /* 1. CUSTOM LIQUID SCROLLBAR */
        ::-webkit-scrollbar {
            width: 8px;
            background: #000000;
        }
        ::-webkit-scrollbar-track {
            background: #000000;
        }
        ::-webkit-scrollbar-thumb {
            background: linear-gradient(180deg, #00ff88 0%, #005533 100%);
            border-radius: 10px;
        }
        ::-webkit-scrollbar-thumb:hover {
            background: #00ff88;
            box-shadow: 0 0 15px rgba(0, 255, 136, 0.5);
        }

        /* 2. THE FRAME BUSTER */
        [data-testid="stAppViewContainer"] {
            background-color: #000000 !important;
        }
        [data-testid="stHeader"], [data-testid="stToolbar"] {
            display: none !important;
        }
        .block-container {
            padding: 0 !important;
            max-width: 100% !important;
        }

        /* 3. GLOBAL STYLING & ANIMATIONS */
        html, body, .main {
            font-family: 'Plus Jakarta Sans', sans-serif;
            color: #ffffff;
            scroll-behavior: smooth;
        }

        @keyframes fadeInUp {
            from { opacity: 0; transform: translateY(40px); }
            to { opacity: 1; transform: translateY(0); }
        }

        @keyframes glowPulse {
            0% { box-shadow: 0 0 5px rgba(0, 255, 136, 0.2); }
            50% { box-shadow: 0 0 20px rgba(0, 255, 136, 0.4); }
            100% { box-shadow: 0 0 5px rgba(0, 255, 136, 0.2); }
        }

        /* 4. HERO SECTION */
        .hero {
            height: 90vh;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            background: radial-gradient(circle at 50% 50%, #111 0%, #000 100%);
            border-bottom: 1px solid rgba(255,255,255,0.05);
            text-align: center;
        }

        .hero-title {
            font-family: 'Space Grotesk', sans-serif;
            font-size: clamp(3.5rem, 10vw, 7.5rem);
            font-weight: 700;
            line-height: 0.9;
            background: linear-gradient(180deg, #FFFFFF 0%, #555555 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            animation: fadeInUp 1s ease-out;
        }

        /* 5. ELITE GLASS CARDS */
        .glass-card {
            background: rgba(255, 255, 255, 0.02);
            border: 1px solid rgba(255, 255, 255, 0.08);
            border-radius: 32px;
            padding: 3rem;
            backdrop-filter: blur(20px);
            transition: all 0.6s cubic-bezier(0.19, 1, 0.22, 1);
            animation: fadeInUp 1.2s ease-out;
        }
        .glass-card:hover {
            border-color: rgba(0, 255, 136, 0.4);
            background: rgba(255, 255, 255, 0.04);
            transform: translateY(-10px);
        }

        /* 6. SLIDER CUSTOMIZATION */
        .stSlider [data-baseweb="slider"] {
            padding-top: 2rem;
            margin-bottom: 3rem;
        }
        /* Slider Track */
        .stSlider [data-baseweb="slider"] > div:first-child {
            background: rgba(255, 255, 255, 0.1) !important;
            height: 6px !important;
        }
        /* Slider Handle */
        .stSlider [data-baseweb="slider"] [role="slider"] {
            background-color: #00ff88 !important;
            border: 3px solid #fff !important;
            height: 24px !important;
            width: 24px !important;
            transition: transform 0.3s cubic-bezier(0.175, 0.885, 0.32, 1.275) !important;
        }
        .stSlider [data-baseweb="slider"] [role="slider"]:hover {
            transform: scale(1.3) !important;
            box-shadow: 0 0 20px #00ff88 !important;
        }

        /* 7. BUTTONS & RESULTS */
        .stButton button {
            width: 100%;
            background: #ffffff !important;
            color: #000000 !important;
            border-radius: 16px !important;
            padding: 20px !important;
            font-weight: 800 !important;
            letter-spacing: 1px;
            border: none !important;
            transition: 0.4s all !important;
        }
        .stButton button:hover {
            background: #00ff88 !important;
            transform: translateY(-2px);
            box-shadow: 0 10px 30px rgba(0, 255, 136, 0.3);
        }

        .result-value {
            font-family: 'Space Grotesk', sans-serif;
            font-size: 5rem;
            font-weight: 700;
            color: #00ff88;
            line-height: 1;
            text-shadow: 0 0 30px rgba(0, 255, 136, 0.3);
        }
        
        .section-padding { padding: 120px 10%; background: #000; }
        .section-label { color: #00ff88; font-weight: 700; letter-spacing: 2px; font-size: 0.8rem; margin-bottom: 0.5rem; display: block; }
        .section-heading { font-family: 'Space Grotesk', sans-serif; font-size: 3.5rem; font-weight: 700; margin-bottom: 3rem; }

    </style>
""", unsafe_allow_html=True)

# ---------------- 1. HERO SECTION ----------------
st.markdown("""
    <div class="hero">
        <div style="background: rgba(0, 255, 136, 0.1); color: #00ff88; padding: 8px 16px; border-radius: 100px; font-size: 0.7rem; font-weight: 700; letter-spacing: 2px; margin-bottom: 2rem; border: 1px solid rgba(0, 255, 136, 0.2);">
            QUANTUM PREDICTION ENGINE v4.0
        </div>
        <h1 class="hero-title">Predict your<br>net worth.</h1>
        <p style="color: #666; font-size: 1.25rem; max-width: 600px; margin-top: 2rem;">
            Using high-fidelity regression modeling to calculate compensation trajectories in real-time.
        </p>
        <div style="margin-top: 60px; opacity: 0.3; letter-spacing: 4px; font-size: 0.7rem;">DISCOVER YOUR VALUE ↓</div>
    </div>
""", unsafe_allow_html=True)

# ---------------- 2. INPUT & RESULT SECTION ----------------
st.markdown('<div class="section-padding" id="calculator">', unsafe_allow_html=True)

col_input, col_result = st.columns([1, 1.2], gap="large")

with col_input:
    st.markdown('<span class="section-label">01 // PARAMETERS</span>', unsafe_allow_html=True)
    st.markdown('<h2 class="section-heading">Experience</h2>', unsafe_allow_html=True)
    
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    exp = st.slider("Years of Professional Tenure", 0.0, 30.0, 5.0, 0.5)
    st.markdown("<br>", unsafe_allow_html=True)
    calc = st.button("RUN INTELLIGENCE REPORT")
    st.markdown('</div>', unsafe_allow_html=True)

with col_result:
    if model:
        pred = model.predict(np.array([[exp]]))[0]
        
        st.markdown('<span class="section-label">02 // OUTPUT</span>', unsafe_allow_html=True)
        st.markdown('<h2 class="section-heading">Valuation</h2>', unsafe_allow_html=True)
        
        st.markdown(f"""
            <div class="glass-card" style="animation-delay: 0.2s;">
                <p style="color: #888; margin-bottom: 0.5rem; letter-spacing: 1px;">ESTIMATED ANNUAL BASE</p>
                <div class="result-value">${pred:,.0f}</div>
                <div style="margin-top: 2rem; padding: 1.5rem; background: rgba(0, 255, 136, 0.03); border-radius: 20px; border: 1px solid rgba(0, 255, 136, 0.1);">
                    <p style="color: #00ff88; font-size: 0.85rem; line-height: 1.6;">
                        <b>MARKET ANALYSIS:</b> Based on current industry volatility, your high-confidence range is 
                        <b>${pred*0.94:,.0f} — ${pred*1.06:,.0f}</b>.
                    </p>
                </div>
            </div>
        """, unsafe_allow_html=True)
    else:
        st.error("Intelligence Model not found in root directory.")

st.markdown('</div>', unsafe_allow_html=True)

# ---------------- 3. ANALYTICS SECTION ----------------
st.markdown('<div class="section-padding" style="background: #050505; border-top: 1px solid rgba(255,255,255,0.03);">', unsafe_allow_html=True)
st.markdown('<span class="section-label">03 // ANALYTICS</span>', unsafe_allow_html=True)
st.markdown('<h2 class="section-heading">Market Projection</h2>', unsafe_allow_html=True)

# Plotting
if model:
    x_plot = np.linspace(0, 30, 100)
    y_plot = model.predict(x_plot.reshape(-1, 1))
    chart_data = pd.DataFrame({'Exp': x_plot, 'Salary': y_plot}).set_index('Exp')
    st.line_chart(chart_data, color="#00ff88")

st.markdown('</div>', unsafe_allow_html=True)

# ---------------- 4. FOOTER ----------------
st.markdown("""
    <div style="padding: 100px 10%; background: #000; border-top: 1px solid rgba(255,255,255,0.05); text-align: center;">
        <p style="color: #333; font-size: 0.7rem; letter-spacing: 3px; font-weight: 700;">
            TERMINAL ACCESS: GRANTED • ENCRYPTION: ACTIVE • 2025 PRODUCT ENGINEERING <br>Prashanth</>
        </p>
    </div>
""", unsafe_allow_html=True)