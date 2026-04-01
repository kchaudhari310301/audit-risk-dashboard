"""
data_transform.py
------------------
Transformation logic and data models to support consistent
cross-functional reporting across audit and risk datasets.
Standardizes 3 department data sources into a unified schema.
"""

import pandas as pd
import numpy as np
import os


def load_department_data(filepath: str, department: str) -> pd.DataFrame:
    """Load and tag data from a single department."""
    df = pd.read_csv(filepath)
    df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]
    df["department"] = department
    print(f"[TRANSFORM] Loaded {len(df):,} records from {department}")
    return df


def standardize_schema(df: pd.DataFrame) -> pd.DataFrame:
    """
    Enforce a consistent schema across all department datasets.
    Required columns: date, department, severity, control_failed, resolution_days
    """
    required_cols = ["date", "department", "severity", "control_failed", "resolution_days"]
    for col in required_cols:
        if col not in df.columns:
            df[col] = np.nan
            print(f"[TRANSFORM] Added missing column: {col}")

    # Normalize severity values
    if "severity" in df.columns:
        df["severity"] = df["severity"].str.strip().str.capitalize()
        df["severity"] = df["severity"].where(df["severity"].isin(["Low", "Medium", "High"]), other="Unknown")

    # Parse dates
    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"], errors="coerce")

    # Enforce boolean control_failed
    if "control_failed" in df.columns:
        df["control_failed"] = df["control_failed"].fillna(0).astype(int)

    return df


def merge_departments(dfs: list) -> pd.DataFrame:
    """Merge multiple department DataFrames into a single unified dataset."""
    combined = pd.concat(dfs, ignore_index=True)
    combined = combined.sort_values("date").reset_index(drop=True)
    print(f"[TRANSFORM] Merged dataset: {len(combined):,} total records across {combined['department'].nunique()} departments")
    return combined


def build_monthly_summary(df: pd.DataFrame) -> pd.DataFrame:
    """
    Aggregate records into a monthly summary per department.
    Supports consistent cross-functional reporting.
    """
    df["month"] = df["date"].dt.to_period("M")
    summary = df.groupby(["month", "department"]).agg(
        total_records=("control_failed", "count"),
        control_failures=("control_failed", "sum"),
        failure_rate_pct=("control_failed", lambda x: round(x.mean() * 100, 2)),
        avg_resolution_days=("resolution_days", "mean"),
        high_severity_count=("severity", lambda x: (x == "High").sum()),
    ).reset_index()
    summary["month"] = summary["month"].astype(str)
    return summary


def export_to_excel(df: pd.DataFrame, summary: pd.DataFrame, output_path: str = "outputs/unified_data.xlsx"):
    """Export full dataset and monthly summary to Excel."""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
        df.to_excel(writer, sheet_name="Full Data", index=False)
        summary.to_excel(writer, sheet_name="Monthly Summary", index=False)
    print(f"[TRANSFORM] Exported to {output_path}")


if __name__ == "__main__":
    INPUT = "data/processed/audit_data_clean.csv"

    if not os.path.exists(INPUT):
        print(f"[TRANSFORM] File not found: {INPUT}. Run generate_sample_data.py first.")
    else:
        df = pd.read_csv(INPUT)
        df = standardize_schema(df)
        summary = build_monthly_summary(df)
        export_to_excel(df, summary)
        print("\n[TRANSFORM] Transformation complete.")
        print(summary.head(10).to_string(index=False))
