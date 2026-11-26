import streamlit as st
import pandas as pd
from detector import detect_anomalies

st.set_page_config(page_title="BURS VAT Anomaly Detection", layout="wide")

st.title("🇧🇼 BURS E-Invoicing Anomaly Detection Engine")
st.markdown("""
**Prototype System for Botswana Unified Revenue Service**  
*Addressing the 3.5% VAT Compliance Gap via Real-Time Risk Scoring.*
""")

# Load data
try:
    anomalies_df = detect_anomalies()
except FileNotFoundError:
    st.error("Data not found. Please run `python data/generate.py` first.")
    st.stop()

# Metrics Row
col1, col2, col3 = st.columns(3)
col1.metric("Total Anomalies Flagged", len(anomalies_df))
col2.metric("Total Value at Risk (BWP)", f"{anomalies_df['amount'].sum():,.2f}")
col3.metric("System Status", "Active")

# Data Table
st.subheader("Flagged Invoices for Manual Review")
st.dataframe(
    anomalies_df,
    use_container_width=True,
    column_config={
        "invoice_number": "Invoice #",
        "seller": "Seller Entity",
        "amount": st.column_config.NumberColumn("Amount (BWP)", format="%.2f"),
        "reason": "Triggered Rule"
    }
)

# Filter by Rule
st.sidebar.header("Filter Options")
rule_filter = st.sidebar.selectbox("Filter by Anomaly Type", ["All"] + list(anomalies_df['reason'].unique()))
if rule_filter != "All":
    st.dataframe(anomalies_df[anomalies_df['reason'] == rule_filter])
