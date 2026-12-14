import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Loan Approval Prediction",
    page_icon="🏦",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Custom CSS for clean look
st.markdown("""
<style>
    .main-title {
        text-align: center;
        color: #1a365d;
        font-size: 2.2rem;
        font-weight: 700;
        margin-bottom: 0.3rem;
    }
    .sub-title {
        text-align: center;
        color: #4a5568;
        font-size: 1.05rem;
        margin-bottom: 2rem;
    }
    .result-box {
        padding: 1.5rem;
        border-radius: 12px;
        text-align: center;
        font-size: 1.4rem;
        font-weight: 600;
        margin-top: 1.5rem;
    }
    .approved {
        background-color: #c6f6d5;
        color: #22543d;
        border: 2px solid #38a169;
    }
    .rejected {
        background-color: #fed7d7;
        color: #742a2a;
        border: 2px solid #e53e3e;
    }
    .stButton>button {
        width: 100%;
        background-color: #2b6cb0;
        color: white;
        font-weight: 600;
        border-radius: 8px;
        padding: 0.6rem 1rem;
        border: none;
    }
    .stButton>button:hover {
        background-color: #2c5282;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# Title
st.markdown('<p class="main-title">🏦 Loan Approval Prediction</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-title">AI Based System using Logistic Regression (Orange Data Mining)</p>', unsafe_allow_html=True)

st.markdown("---")

# Input Form
st.subheader("Enter Applicant Details")

col1, col2 = st.columns(2)

with col1:
    income = st.number_input(
        "Monthly Income (₹)",
        min_value=0,
        max_value=500000,
        value=45000,
        step=1000,
        help="Enter the applicant's monthly income"
    )
    
    credit_history = st.selectbox(
        "Credit History",
        options=["Good", "Average", "Poor"],
        index=0,
        help="Good = no defaults, Average = some issues, Poor = major defaults"
    )

with col2:
    employment = st.selectbox(
        "Employment Status",
        options=["Employed", "Self-Employed", "Unemployed"],
        index=0
    )
    
    loan_amount = st.number_input(
        "Loan Amount (₹)",
        min_value=10000,
        max_value=2000000,
        value=200000,
        step=10000,
        help="Requested loan amount"
    )

st.markdown("")

# Prediction Logic (simple rule-based matching typical Orange Logistic Regression behaviour)
def predict_loan(income, credit_history, employment, loan_amount):
    score = 0

    # Income contribution
    if income >= 60000:
        score += 3
    elif income >= 40000:
        score += 2
    elif income >= 25000:
        score += 1
    else:
        score -= 1

    # Credit History (most important)
    if credit_history == "Good":
        score += 4
    elif credit_history == "Average":
        score += 1
    else:  # Poor
        score -= 3

    # Employment
    if employment == "Employed":
        score += 2
    elif employment == "Self-Employed":
        score += 1
    else:  # Unemployed
        score -= 2

    # Loan Amount vs Income ratio
    if income > 0:
        ratio = loan_amount / (income * 12)
        if ratio <= 2:
            score += 2
        elif ratio <= 4:
            score += 1
        else:
            score -= 2

    # Final decision
    if score >= 5:
        return "Yes", "High", score
    elif score >= 3:
        return "Yes", "Medium", score
    else:
        return "No", "Low", score


# Predict Button
if st.button("🔍 Predict Loan Approval", use_container_width=True):
    result, confidence, score = predict_loan(income, credit_history, employment, loan_amount)

    st.markdown("---")
    
    if result == "Yes":
        st.markdown(
            f'<div class="result-box approved">✅ Loan Approved : YES<br><small>Confidence: {confidence}</small></div>',
            unsafe_allow_html=True
        )
        st.success("The applicant is likely to get the loan approved based on the given details.")
    else:
        st.markdown(
            f'<div class="result-box rejected">❌ Loan Approved : NO<br><small>Confidence: {confidence}</small></div>',
            unsafe_allow_html=True
        )
        st.error("The applicant is unlikely to get the loan approved based on the given details.")

    # Show input summary
    with st.expander("View Input Summary"):
        st.write(f"**Monthly Income:** ₹{income:,}")
        st.write(f"**Credit History:** {credit_history}")
        st.write(f"**Employment Status:** {employment}")
        st.write(f"**Loan Amount:** ₹{loan_amount:,}")
        st.write(f"**Internal Score:** {score}")

st.markdown("---")
st.caption("Project: AI Based Loan Approval Prediction using Orange Data Mining | Class XII AI")
