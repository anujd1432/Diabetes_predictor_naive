import streamlit as st
import joblib
import numpy as np
import warnings
warnings.filterwarnings("ignore")

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Diabetes Risk Predictor",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Load model ─────────────────────────────────────────────────────────────────
@st.cache_resource
def load_model():
    return joblib.load("C:/Users/amand/Downloads/diabites.pkl")

model = load_model()

# ── Custom CSS ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@700;900&family=Nunito:wght@400;600;700&display=swap');

/* ── Global ── */
html, body, [class*="css"] {
    font-family: 'Nunito', sans-serif;
    background-color: #0d0d1a;
    color: #e0e0f0;
}

/* ── Gradient animated background ── */
.stApp {
    background: linear-gradient(135deg, #0d0d1a 0%, #0f1535 40%, #160d2b 70%, #0d0d1a 100%);
    min-height: 100vh;
}

/* ── Header ── */
.hero-title {
    font-family: 'Orbitron', monospace;
    font-size: 2.8rem;
    font-weight: 900;
    text-align: center;
    background: linear-gradient(90deg, #ff6ec7, #a855f7, #38bdf8, #34d399);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-bottom: 0.2rem;
    letter-spacing: 2px;
}
.hero-sub {
    text-align: center;
    color: #94a3b8;
    font-size: 1rem;
    margin-bottom: 2rem;
    letter-spacing: 1px;
}

/* ── Cards ── */
.metric-card {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 16px;
    padding: 1.2rem 1rem;
    text-align: center;
    backdrop-filter: blur(8px);
    transition: transform 0.2s;
}
.metric-card:hover { transform: translateY(-4px); }
.metric-label {
    font-size: 0.75rem;
    text-transform: uppercase;
    letter-spacing: 2px;
    color: #94a3b8;
    margin-bottom: 0.3rem;
}
.metric-value {
    font-family: 'Orbitron', monospace;
    font-size: 1.5rem;
    font-weight: 700;
}

/* ── Sliders ── */
.stSlider > div { padding: 0; }

/* ── Input labels ── */
label { color: #cbd5e1 !important; font-weight: 600; }

/* ── Predict button ── */
div.stButton > button {
    width: 100%;
    padding: 0.9rem 2rem;
    font-family: 'Orbitron', monospace;
    font-size: 1rem;
    font-weight: 700;
    letter-spacing: 2px;
    border: none;
    border-radius: 12px;
    background: linear-gradient(135deg, #7c3aed, #db2777, #0ea5e9);
    color: white;
    cursor: pointer;
    transition: all 0.3s;
    box-shadow: 0 0 20px rgba(124,58,237,0.4);
}
div.stButton > button:hover {
    transform: scale(1.02);
    box-shadow: 0 0 40px rgba(219,39,119,0.6);
}

/* ── Result boxes ── */
.result-safe {
    background: linear-gradient(135deg, rgba(52,211,153,0.15), rgba(16,185,129,0.05));
    border: 2px solid #34d399;
    border-radius: 20px;
    padding: 2rem;
    text-align: center;
}
.result-risk {
    background: linear-gradient(135deg, rgba(239,68,68,0.15), rgba(220,38,38,0.05));
    border: 2px solid #ef4444;
    border-radius: 20px;
    padding: 2rem;
    text-align: center;
}
.result-emoji { font-size: 4rem; }
.result-title {
    font-family: 'Orbitron', monospace;
    font-size: 1.8rem;
    font-weight: 900;
    margin: 0.5rem 0;
}
.result-msg { color: #cbd5e1; font-size: 0.95rem; line-height: 1.6; }

/* ── Section title ── */
.section-title {
    font-family: 'Orbitron', monospace;
    font-size: 0.85rem;
    letter-spacing: 3px;
    color: #a855f7;
    text-transform: uppercase;
    margin-bottom: 0.8rem;
    border-left: 3px solid #a855f7;
    padding-left: 0.7rem;
}

/* ── Probability bar ── */
.prob-bar-bg {
    background: rgba(255,255,255,0.08);
    border-radius: 999px;
    height: 12px;
    margin-top: 0.4rem;
    overflow: hidden;
}
.prob-bar-fill-safe {
    height: 100%;
    border-radius: 999px;
    background: linear-gradient(90deg, #34d399, #10b981);
    transition: width 0.8s ease;
}
.prob-bar-fill-risk {
    height: 100%;
    border-radius: 999px;
    background: linear-gradient(90deg, #f97316, #ef4444);
    transition: width 0.8s ease;
}

/* ── Divider ── */
hr { border-color: rgba(255,255,255,0.08) !important; }

/* ── Number input ── */
.stNumberInput input {
    background: rgba(255,255,255,0.05) !important;
    border: 1px solid rgba(255,255,255,0.15) !important;
    border-radius: 10px !important;
    color: #e2e8f0 !important;
}

/* ── Tooltip badge ── */
.badge {
    display: inline-block;
    font-size: 0.7rem;
    padding: 2px 8px;
    border-radius: 999px;
    margin-left: 6px;
    font-weight: 600;
}
.badge-blue { background: rgba(56,189,248,0.2); color: #38bdf8; }
.badge-pink { background: rgba(236,72,153,0.2); color: #ec4899; }
.badge-green { background: rgba(52,211,153,0.2); color: #34d399; }
</style>
""", unsafe_allow_html=True)

# ── Header ─────────────────────────────────────────────────────────────────────
st.markdown('<div class="hero-title">🩺 DIABETES RISK PREDICTOR</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-sub">Powered by Gaussian Naïve Bayes · PIMA Indians Diabetes Dataset</div>', unsafe_allow_html=True)

st.markdown("---")

# ── Top stat cards ──────────────────────────────────────────────────────────────
c1, c2, c3, c4 = st.columns(4)
with c1:
    st.markdown("""<div class="metric-card">
        <div class="metric-label">Model</div>
        <div class="metric-value" style="color:#a855f7;font-size:1rem;">Gaussian NB</div>
    </div>""", unsafe_allow_html=True)
with c2:
    st.markdown("""<div class="metric-card">
        <div class="metric-label">Features</div>
        <div class="metric-value" style="color:#38bdf8;">8</div>
    </div>""", unsafe_allow_html=True)
with c3:
    st.markdown("""<div class="metric-card">
        <div class="metric-label">Classes</div>
        <div class="metric-value" style="color:#34d399;">2</div>
    </div>""", unsafe_allow_html=True)
with c4:
    st.markdown("""<div class="metric-card">
        <div class="metric-label">Status</div>
        <div class="metric-value" style="color:#34d399;font-size:1rem;">✓ Ready</div>
    </div>""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── Input form ─────────────────────────────────────────────────────────────────
left, right = st.columns([1.2, 1], gap="large")

with left:
    st.markdown('<div class="section-title">🔬 Patient Health Metrics</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        pregnancies = st.number_input(
            "🤰 Pregnancies", min_value=0, max_value=20, value=1, step=1,
            help="Number of times pregnant"
        )
        blood_pressure = st.number_input(
            "💓 Blood Pressure (mm Hg)", min_value=0, max_value=150, value=72, step=1,
            help="Diastolic blood pressure"
        )
        insulin = st.number_input(
            "💉 Insulin (mu U/ml)", min_value=0, max_value=900, value=80, step=1,
            help="2-Hour serum insulin"
        )
        dpf = st.number_input(
            "🧬 Diabetes Pedigree", min_value=0.0, max_value=3.0, value=0.47, step=0.01,
            format="%.2f", help="Diabetes pedigree function"
        )

    with col2:
        glucose = st.number_input(
            "🍬 Glucose (mg/dL)", min_value=0, max_value=300, value=117, step=1,
            help="Plasma glucose concentration"
        )
        skin_thickness = st.number_input(
            "📏 Skin Thickness (mm)", min_value=0, max_value=100, value=23, step=1,
            help="Triceps skin fold thickness"
        )
        bmi = st.number_input(
            "⚖️ BMI (kg/m²)", min_value=0.0, max_value=70.0, value=32.0, step=0.1,
            format="%.1f", help="Body mass index"
        )
        age = st.number_input(
            "🎂 Age (years)", min_value=1, max_value=120, value=29, step=1,
            help="Age in years"
        )

    st.markdown("<br>", unsafe_allow_html=True)
    predict_btn = st.button("⚡ PREDICT DIABETES RISK", use_container_width=True)

# ── Result panel ───────────────────────────────────────────────────────────────
with right:
    st.markdown('<div class="section-title">📊 Prediction Result</div>', unsafe_allow_html=True)

    if predict_btn:
        features = np.array([[pregnancies, glucose, blood_pressure, skin_thickness,
insulin, bmi, dpf, age]])

        with st.spinner("Analysing..."):
            prediction = model.predict(features)[0]
            proba = model.predict_proba(features)[0]

        prob_no  = round(proba[0] * 100, 1)
        prob_yes = round(proba[1] * 100, 1)

        if prediction == 0:
            st.markdown(f"""
            <div class="result-safe">
                <div class="result-emoji">✅</div>
                <div class="result-title" style="color:#34d399;">LOW RISK</div>
                <p class="result-msg">
                    Great news! Based on the provided metrics, the model predicts 
                    <strong>no diabetes detected</strong>. Continue maintaining 
                    a healthy lifestyle with regular check-ups.
                </p>
            </div>""", unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="result-risk">
                <div class="result-emoji">⚠️</div>
                <div class="result-title" style="color:#ef4444;">HIGH RISK</div>
                <p class="result-msg">
                    The model predicts a <strong>high likelihood of diabetes</strong>. 
                    Please consult a healthcare professional for proper diagnosis 
                    and personalized medical advice.
                </p>
            </div>""", unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown('<div class="section-title">📈 Confidence Scores</div>', unsafe_allow_html=True)

        # No diabetes bar
        st.markdown(f"""
        <div style="margin-bottom:1rem;">
            <div style="display:flex;justify-content:space-between;align-items:center;">
                <span style="color:#34d399;font-weight:700;">✅ No Diabetes</span>
                <span style="font-family:'Orbitron',monospace;color:#34d399;font-size:1.1rem;">{prob_no}%</span>
            </div>
            <div class="prob-bar-bg"><div class="prob-bar-fill-safe" style="width:{prob_no}%"></div></div>
        </div>
        """, unsafe_allow_html=True)

        # Diabetes bar
        st.markdown(f"""
        <div style="margin-bottom:1rem;">
            <div style="display:flex;justify-content:space-between;align-items:center;">
                <span style="color:#ef4444;font-weight:700;">⚠️ Diabetes</span>
                <span style="font-family:'Orbitron',monospace;color:#ef4444;font-size:1.1rem;">{prob_yes}%</span>
            </div>
            <div class="prob-bar-bg"><div class="prob-bar-fill-risk" style="width:{prob_yes}%"></div></div>
        </div>
        """, unsafe_allow_html=True)

        # Feature summary
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown('<div class="section-title">📋 Input Summary</div>', unsafe_allow_html=True)
        summary_data = {
            "Pregnancies": pregnancies, "Glucose": glucose,
            "Blood Pressure": blood_pressure, "Skin Thickness": skin_thickness,
            "Insulin": insulin, "BMI": bmi,
            "Diabetes Pedigree": dpf, "Age": age
        }
        cols = st.columns(4)
        colors = ["#a855f7","#38bdf8","#f97316","#34d399","#ec4899","#facc15","#60a5fa","#f472b6"]
        for i, (k, v) in enumerate(summary_data.items()):
            with cols[i % 4]:
                st.markdown(f"""
                <div style="background:rgba(255,255,255,0.04);border-radius:10px;
                            padding:0.6rem 0.5rem;text-align:center;margin-bottom:0.5rem;
                            border:1px solid {colors[i]}33;">
                    <div style="font-size:0.65rem;color:{colors[i]};letter-spacing:1px;
                                text-transform:uppercase;">{k}</div>
                    <div style="font-family:'Orbitron',monospace;font-size:0.95rem;
                                color:{colors[i]};font-weight:700;">{v}</div>
                </div>""", unsafe_allow_html=True)

    else:
        st.markdown("""
        <div style="background:rgba(255,255,255,0.03);border:1px dashed rgba(255,255,255,0.15);
                    border-radius:20px;padding:3rem;text-align:center;margin-top:1rem;">
            <div style="font-size:3rem;margin-bottom:1rem;">🔮</div>
            <div style="font-family:'Orbitron',monospace;color:#64748b;font-size:0.9rem;
                        letter-spacing:2px;">AWAITING INPUT</div>
            <p style="color:#475569;margin-top:0.5rem;font-size:0.85rem;">
                Fill in the patient metrics on the left<br>and click Predict to see the results.
            </p>
        </div>
        """, unsafe_allow_html=True)

# ── Footer ─────────────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown("""
<div style="text-align:center;color:#334155;font-size:0.78rem;padding:0.5rem 0;">
    ⚠️ This tool is for <strong>educational purposes only</strong> and does not constitute medical advice. 
    Always consult a qualified healthcare professional for diagnosis and treatment.
</div>
""", unsafe_allow_html=True)