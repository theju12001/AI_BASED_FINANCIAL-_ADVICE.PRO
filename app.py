import streamlit as st
from finance_ai import analyze_finances
from insights import get_insights

st.set_page_config(
    page_title="AI Personal Finance Advisor",
    page_icon="💰",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: radial-gradient(circle at top, #0f2027, #203a43, #2c5364);
    color: white;
}

.header {
    text-align: center;
    font-size: 46px;
    font-weight: 800;
    letter-spacing: 1px;
}

.subheader {
    text-align: center;
    font-size: 18px;
    opacity: 0.85;
    margin-bottom: 25px;
}

.glass {
    background: rgba(255,255,255,0.08);
    backdrop-filter: blur(18px);
    border-radius: 22px;
    padding: 28px;
    margin-bottom: 22px;
    box-shadow: 0 10px 40px rgba(0,0,0,0.45);
}

.metric {
    background: rgba(0,0,0,0.45);
    border-radius: 18px;
    padding: 22px;
    text-align: center;
    font-size: 18px;
}

.low { color: #00ff9d; font-weight: bold; }
.medium { color: #ffd166; font-weight: bold; }
.high { color: #ff6b6b; font-weight: bold; }

.tip {
    background: rgba(0,0,0,0.35);
    border-left: 4px solid #00f5ff;
    padding: 16px;
    border-radius: 14px;
    margin: 12px 0;
}
</style>
""", unsafe_allow_html=True)

st.markdown("<div class='header'>💰 AI Personal Finance Advisor</div>", unsafe_allow_html=True)
st.markdown(
    "<div class='subheader'>Smart Budgeting • Spending Intelligence • AI Insights</div>",
    unsafe_allow_html=True
)


st.markdown("<div class='glass'>", unsafe_allow_html=True)
st.markdown("### 💼 Monthly Income & Expenses")

col1, col2, col3 = st.columns(3)
income = col1.number_input("Monthly Income (₹)", min_value=0, value=50000)
rent = col2.number_input("Rent (₹)", min_value=0, value=15000)
food = col3.number_input("Food (₹)", min_value=0, value=8000)

col4, col5, col6 = st.columns(3)
transport = col4.number_input("Transport (₹)", min_value=0, value=3000)
shopping = col5.number_input("Shopping (₹)", min_value=0, value=4000)
others = col6.number_input("Others (₹)", min_value=0, value=2000)

expenses = {
    "Rent": rent,
    "Food": food,
    "Transport": transport,
    "Shopping": shopping,
    "Others": others
}

st.markdown("</div>", unsafe_allow_html=True)


if st.button("🧠 Analyze My Finances"):
    total, savings, risk = analyze_finances(income, expenses)
    tips = get_insights(risk, expenses)

    risk_class = "low" if risk == "Low" else "medium" if risk == "Medium" else "high"

    
    st.markdown("<div class='glass'>", unsafe_allow_html=True)
    st.markdown("### 📊 Financial Overview")

    c1, c2, c3 = st.columns(3)
    c1.markdown(f"<div class='metric'>💸<br><b>Total Expenses</b><br>₹{total}</div>", unsafe_allow_html=True)
    c2.markdown(f"<div class='metric'>💰<br><b>Savings</b><br>₹{savings}</div>", unsafe_allow_html=True)
    c3.markdown(
        f"<div class='metric'>📈<br><b>Spending Risk</b><br>"
        f"<span class='{risk_class}'>{risk}</span></div>",
        unsafe_allow_html=True
    )

    st.markdown("</div>", unsafe_allow_html=True)

   
    st.markdown("<div class='glass'>", unsafe_allow_html=True)
    st.markdown("### 🤖 AI Advisor Insights")

    for tip in tips:
        st.markdown(f"<div class='tip'>✔️ {tip}</div>", unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)


st.markdown("---")
st.caption("⚠️ Educational & advisory purpose only • Not financial or investment advice")
