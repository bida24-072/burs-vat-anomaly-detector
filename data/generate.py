import pandas as pd
import random
from faker import Faker
from datetime import datetime, timedelta

fake = Faker()

def generate_invoices(num_invoices=5000):
    invoices = []
    start_date = datetime(2026, 1, 1)
    
    for i in range(num_invoices):
        # 1. Normal Invoice
        seller = fake.company()
        buyer = fake.company()
        amount = round(random.uniform(100.0, 5000.0), 2)
        invoice_date = start_date + timedelta(days=random.randint(0, 90))
        invoice_num = f"INV-{1000+i}"
        
        # Inject Anomaly: Round Number Clustering (Common in tax evasion, staying just under a threshold)
        if random.random() < 0.05: # 5% of invoices
            amount = float(random.choice([999.00, 4999.00, 49999.00]))
            
        # Inject Anomaly: Duplicate Invoice
        if random.random() < 0.02: # 2% of invoices
            invoice_num = f"INV-{1000+i-1}" # Reuse the previous invoice number
            
        invoices.append({
            "invoice_number": invoice_num,
            "seller": seller,
            "buyer": buyer,
            "amount": amount,
            "date": invoice_date.strftime("%Y-%m-%d")
        })
        
    df = pd.DataFrame(invoices)
    df.to_csv("data/burs_invoices.csv", index=False)
    print(f"Generated {num_invoices} synthetic invoices to data/burs_invoices.csv")

if __name__ == "__main__":
    generate_invoices()
