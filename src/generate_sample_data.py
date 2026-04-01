"""
generate_sample_data.py
------------------------
Generates realistic audit and risk sample data for testing.
Run this first before running any other scripts.
"""

import pandas as pd
import numpy as np
import os

np.random.seed(99)

def generate_audit_data(n: int = 3000) -> pd.DataFrame:
    dates = pd.date_range(start="2023-01-01", periods=n, freq="D")
    df = pd.DataFrame({
        "date": dates,
        "record_id": [f"REC_{i:05d}" for i in range(n)],
        "department": np.random.choice(["Fixed Income", "Derivatives", "Risk"], n, p=[0.4, 0.35, 0.25]),
        "control_failed": np.random.choice([0, 1], n, p=[0.90, 0.10]),
        "severity": np.random.choice(["Low", "Medium", "High"], n, p=[0.55, 0.30, 0.15]),
        "resolution_days": np.random.randint(1, 30, n),
        "issue_type": np.random.choice(["Data Gap", "Pricing Error", "Null Values", "Duplicate", "Schema Mismatch"], n),
        "analyst": np.random.choice(["Analyst_A", "Analyst_B", "Analyst_C"], n),
    })
    # Introduce some nulls
    df.loc[np.random.choice(df.index, 40), "resolution_days"] = np.nan
    df.loc[np.random.choice(df.index, 20), "severity"] = np.nan
    return df

os.makedirs("data/raw", exist_ok=True)
os.makedirs("data/processed", exist_ok=True)

df = generate_audit_data(3000)
df.to_csv("data/raw/audit_data.csv", index=False)
df.to_csv("data/processed/audit_data_clean.csv", index=False)
print(f"Generated {len(df):,} sample audit records → data/raw/audit_data.csv")
