import streamlit as st
import pandas as pd

st.set_page_config(page_title="AML Alert Triage Dashboard", layout="wide")

st.title("AI-Driven AML Alert Triage & False-Positive Reduction")
st.caption("Secondary ML Triage Layer | XGBoost + SHAP | IBM AML Dataset (HI-Small)")

# Load precomputed threshold results
df = pd.read_csv("roi_summary.csv")

# Sidebar business assumptions
st.sidebar.header("Business Assumptions")
monthly_alerts = st.sidebar.number_input("Monthly Alerts", value=100000, step=10000)
mins_per_alert = st.sidebar.number_input("Avg Review Time (mins)", value=20, step=5)
analyst_cost = st.sidebar.number_input("Loaded Analyst Cost ($/hr)", value=45, step=5)

# Main threshold slider
thresh = st.slider("Select Risk Probability Threshold", 0.05, 0.60, 0.40, 0.05)
row = df[df["Threshold"] == round(thresh, 2)].iloc[0]

# Live ROI recalculation
fp_elim = row["FP Eliminated (%)"]
alerts_saved = monthly_alerts * 12 * (fp_elim / 100)
hrs_saved = alerts_saved * (mins_per_alert / 60)
cost_saved = hrs_saved * analyst_cost

col1, col2, col3, col4 = st.columns(4)
col1.metric("Recall (Laundering Caught)", f"{row['Recall (%)']:.2f}%")
col2.metric("False Positives Eliminated", f"{fp_elim:.2f}%")
col3.metric("Annual Hours Saved", f"{hrs_saved:,.0f}")
col4.metric("Annual Cost Savings", f"${cost_saved:,.0f}")

st.divider()

left, right = st.columns(2)
with left:
    st.subheader("Global AML Risk Drivers (SHAP)")
    st.image("shap_global_summary.png", use_container_width=True)
with right:
    st.subheader("Single High-Risk Alert Explanation")
    st.image("shap_single_alert_waterfall.png", use_container_width=True)