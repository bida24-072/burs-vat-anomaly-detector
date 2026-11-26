import pandas as pd

def detect_anomalies(filepath="data/burs_invoices.csv"):
    df = pd.read_csv(filepath)
    anomalies = []
    
    # Rule 1: Round Number Clustering
    # VAT evasion often involves amounts like 999.00 or 4999.00 to stay under reporting limits
    suspicious_amounts = [999.00, 4999.00, 49999.00]
    for index, row in df[df['amount'].isin(suspicious_amounts)].iterrows():
        anomalies.append({
            "invoice_number": row['invoice_number'],
            "seller": row['seller'],
            "amount": row['amount'],
            "reason": "Rule 1: Round Number Clustering (Threshold Evasion)"
        })

    # Rule 2: Duplicate Invoice Numbers
    # Same invoice number appearing more than once
    duplicates = df[df.duplicated(subset=['invoice_number'], keep=False)]
    for index, row in duplicates.iterrows():
        # Avoid double-counting if it was already flagged by Rule 1
        if not any(a['invoice_number'] == row['invoice_number'] for a in anomalies):
            anomalies.append({
                "invoice_number": row['invoice_number'],
                "seller": row['seller'],
                "amount": row['amount'],
                "reason": "Rule 2: Duplicate Invoice Number Detected"
            })

    # Rule 3: High Value Anomaly
    # Invoices over 45,000 BWP trigger manual review
    high_value = df[df['amount'] > 45000.0]
    for index, row in high_value.iterrows():
        if not any(a['invoice_number'] == row['invoice_number'] for a in anomalies):
            anomalies.append({
                "invoice_number": row['invoice_number'],
                "seller": row['seller'],
                "amount": row['amount'],
                "reason": "Rule 3: High-Value Transaction (>45k BWP)"
            })

    return pd.DataFrame(anomalies)

if __name__ == "__main__":
    print("Running BURS Anomaly Detector...")
    flagged = detect_anomalies()
    print(f"Found {len(flagged)} anomalies.")
    flagged.to_csv("data/flagged_anomalies.csv", index=False)
    print("Results saved to data/flagged_anomalies.csv")
