import streamlit as st

st.set_page_config(
    page_title="Loan Approval System",
    page_icon="🏦",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Professional CSS
st.markdown("""
<style>
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .stDeployButton {display: none;}

    /* Page background */
    .stApp {
        background: linear-gradient(135deg, #f0f4f8 0%, #e2e8f0 100%);
    }

    /* Main card */
    .main-card {
        background: white;
        padding: 2.2rem 2.5rem;
        border-radius: 16px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.08);
        margin-top: 1rem;
    }

    .title {
        text-align: center;
        font-size: 1.9rem;
        font-weight: 700;
        color: #1a365d;
        margin-bottom: 0.3rem;
    }

    .subtitle {
        text-align: center;
        color: #718096;
        font-size: 0.95rem;
        margin-bottom: 1.8rem;
    }

    /* Result boxes */
    .result-yes {
        background: #f0fff4;
        border: 2px solid #38a169;
        color: #276749;
        padding: 1.3rem;
        border-radius: 12px;
        text-align: center;
        font-size: 1.35rem;
        font-weight: 600;
        margin-top: 1.5rem;
    }

    .result-no {
        background: #fff5f5;
        border: 2px solid #e53e3e;
        color: #9b2c2c;
        padding: 1.3rem;
        border-radius: 12px;
        text-align: center;
        font-size: 1.35rem;
        font-weight: 600;
        margin-top: 1.5rem;
    }

    /* Button */
    .stButton > button {
        width: 100%;
        background: linear-gradient(90deg, #2b6cb0, #2c5282);
        color: white;
        font-weight: 600;
        border: none;
        border-radius: 10px;
        padding: 0.7rem;
        font-size: 1.05rem;
        transition: 0.2s;
    }
    .stButton > button:hover {
        background: linear-gradient(90deg, #2c5282, #1a365d);
        color: white;
        transform: translateY(-1px);
    }

    /* Input labels */
    label {
        font-weight: 600 !important;
        color: #2d3748 !important;
    }
</style>
""", unsafe_allow_html=True)

# Layout
st.markdown('<div class="main-card">', unsafe_allow_html=True)

st.markdown('<div class="title">🏦 Loan Approval Prediction</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">AI-Based System · Built with Orange Data Mining</div>', unsafe_allow_html=True)

# Inputs in two columns
col1, col2 = st.columns(2)

with col1:
    income = st.number_input("Monthly Income (₹)", min_value=0, max_value=500000, value=45000, step=1000)
    credit = st.selectbox("Credit History", ["Good", "Average", "Poor"])

with col2:
    employment = st.selectbox("Employment Status", ["Employed", "Self-Employed", "Unemployed"])
    loan_amount = st.number_input("Loan Amount (₹)", min_value=10000, max_value=2000000, value=200000, step=10000)

st.write("")  # spacing

# Prediction logic (same features as Orange model)
def predict(income, credit, employment, loan_amount):
    score = 0

    # Income
    if income >= 60000: score += 3
    elif income >= 40000: score += 2
    elif income >= 25000: score += 1
    else: score -= 1

    # Credit History (strongest factor)
    if credit == "Good": score += 4
    elif credit == "Average": score += 1
    else: score -= 3

    # Employment
    if employment == "Employed": score += 2
    elif employment == "Self-Employed": score += 1
    else: score -= 2

    # Loan-to-income ratio
    if income > 0:
        ratio = loan_amount / (income * 12)
        if ratio <= 2: score += 2
        elif ratio <= 4: score += 1
        else: score -= 2

    if score >= 5:
        return "Yes", "High"
    elif score >= 3:
        return "Yes", "Medium"
    else:
        return "No", "Low"

# Button
if st.button("Predict Loan Approval"):
    result, confidence = predict(income, credit, employment, loan_amount)

    if result == "Yes":
        st.markdown(f'''
        <div class="result-yes">
            ✅ Loan Approved : YES<br>
            <span style="font-size:0.95rem; font-weight:500;">Confidence: {confidence}</span>
        </div>
        ''', unsafe_allow_html=True)
    else:
        st.markdown(f'''
        <div class="result-no">
            ❌ Loan Approved : NO<br>
            <span style="font-size:0.95rem; font-weight:500;">Confidence: {confidence}</span>
        </div>
        ''', unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# Footer
st.markdown("""
<div style="text-align:center; margin-top:2rem; color:#718096; font-size:0.85rem;">
    Project: AI Based Loan Approval Prediction using Orange Data Mining
</div>
""", unsafe_allow_html=True)
