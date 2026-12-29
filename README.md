# AI-Driven AML Alert Triage & False-Positive Reduction

An interactive Streamlit dashboard demonstrating a **secondary ML triage layer (XGBoost + SHAP)** designed to reduce false-positive alert fatigue in Anti-Money Laundering (AML) transaction monitoring. Built on the **IBM AML Dataset (HI-Small)** and aligned with **SR 11-7** model risk management practices.

**[Live Dashboard](https://aml-dashboard-f3jq23dp9xxrdwfjzojxf6.streamlit.app)**

---

## Business Impact & Key Results

At the recommended risk probability threshold of **0.40** (using default assumptions of 100,000 monthly alerts, 20 minutes per review, and a $45/hr loaded analyst cost):

| Metric | Value |
| :--- | :--- |
| **Recall (Laundering Caught)** | `95.34%` |
| **False Positives Eliminated** | `90.23%` |
| **Annual Analyst Hours Saved** | `360,920 hrs` |
| **Annual Cost Savings** | `$16,241,400` |
| **Model Stability (PSI)** | `0.1002` *(Borderline Stable / Moderate Drift)* |

---

## Features

- **Interactive Risk Threshold Tuning:** Adjust the probability cutoff to inspect the real-time trade-off between laundering recall and false-positive reduction.
- **Dynamic ROI Calculator:** Modify monthly alert volume, average review time, and loaded analyst cost to estimate operational savings for any compliance team.
- **Global & Local Explainability (SHAP):**
  - *Global Summary:* Identifies top transaction-level risk drivers (e.g., payment format, transaction frequency).
  - *Single-Alert Waterfall:* Explains exactly why an individual high-risk alert was escalated, supporting audit-ready investigation memos.
- **Model Governance (SR 11-7 Aligned):** Evaluated with a Population Stability Index (**PSI = 0.1002**), establishing a monitoring baseline well below the `0.25` retraining trigger.

---

## Repository Structure

```text
aml-dashboard/
├── app.py                          # Main Streamlit dashboard application
├── requirements.txt                # Python dependencies (streamlit, pandas)
├── roi_summary.csv                 # Pre-computed threshold, recall & FP reduction metrics
├── shap_global_summary.png         # Global SHAP feature importance plot
└── shap_single_alert_waterfall.png # Individual high-risk alert SHAP explanation
