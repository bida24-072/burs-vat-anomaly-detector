# BURS VAT E-Invoicing Anomaly Detector (Prototype)

> **Target:** Botswana Unified Revenue Service (BURS) · **Context:** Addressing the 3.5% VAT Compliance Gap.

## The Problem
The IMF reports that Botswana's VAT compliance gap has widened to 3.5% of GDP. As BURS rolls out mandatory e-invoicing in March 2026, the challenge will no longer be collecting invoices—it will be processing millions of them in real-time to catch tax evasion. BURS lacks a publicly demonstrable, lightweight anomaly detection engine.

## The Solution
This prototype is a Python-based pipeline that:
1. **Generates Synthetic Data:** Creates 5,000 realistic invoices, deliberately injecting anomalies (duplicate invoice numbers, threshold evasion amounts).
2. **Applies Rule-Based Detection:** Scans the data for known tax evasion patterns (Round Number Clustering, Duplicate Invoices, High-Value Thresholds).
3. **Visualizes Risk:** Provides an interactive Streamlit dashboard for BURS case officers to review flagged invoices and total Value at Risk (VAR).

## Why Synthetic Data?
Real BURS taxpayer data is strictly confidential. This system uses a synthetic data generator so the detection logic is fully public and testable. When plugged into a real BURS database, the rules apply immediately.

## How to Run Locally
1. Clone the repo.
2. Install dependencies: `pip install -r requirements.txt`
3. Generate synthetic data: `python data/generate.py`
4. Launch the dashboard: `streamlit run dashboard.py`

---
**Author:** Theo Anold Gaopalelwe  
*Founder, AXIOMIQ Digital Innovations*  
[GitHub Profile](https://github.com/bida24-072)
