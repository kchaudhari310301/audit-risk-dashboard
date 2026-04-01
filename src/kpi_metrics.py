"""
kpi_metrics.py
---------------
Calculates 15+ data integrity and operational KPIs across departments.
Outputs results to Excel for dashboard integration.

KPIs tracked:
  Data Quality:    null rate, duplicate rate, schema compliance
  Operations:      control failure rate, avg resolution days, open issues
  Risk:            high severity count, repeat failure rate, escalation rate
  Performance:     records processed, dept coverage, data completeness
"""

import pandas as pd
import numpy as np
import os


def compute_data_quality_kpis(df: pd.DataFrame) -> dict:
    return {
        "total_records": len(df),
        "null_rate_pct": round(df.isnull().mean().mean() * 100, 2),
        "duplicate_rate_pct": round(df.duplicated().mean() * 100, 2),
        "schema_completeness_pct": round((df.notnull().sum().sum() / df.size) * 100, 2),
        "unique_departments": df["department"].nunique() if "department" in df.columns else None,
    }


def compute_operational_kpis(df: pd.DataFrame) -> dict:
    kpis = {}
    if "control_failed" in df.columns:
        kpis["total_control_failures"] = int(df["control_failed"].sum())
        kpis["control_failure_rate_pct"] = round(df["control_failed"].mean() * 100, 2)
    if "resolution_days" in df.columns:
        kpis["avg_resolution_days"] = round(df["resolution_days"].mean(), 2)
        kpis["max_resolution_days"] = int(df["resolution_days"].max())
        kpis["records_resolved_under_7_days"] = int((df["resolution_days"] <= 7).sum())
    return kpis


def compute_risk_kpis(df: pd.DataFrame) -> dict:
    kpis = {}
    if "severity" in df.columns:
        kpis["high_severity_count"] = int((df["severity"] == "High").sum())
        kpis["medium_severity_count"] = int((df["severity"] == "Medium").sum())
        kpis["high_severity_rate_pct"] = round((df["severity"] == "High").mean() * 100, 2)
    if "control_failed" in df.columns and "department" in df.columns:
        dept_failures = df.groupby("department")["control_failed"].mean() * 100
        kpis["dept_with_highest_failure_rate"] = dept_failures.idxmax()
        kpis["highest_failure_rate_pct"] = round(dept_failures.max(), 2)
    return kpis


def compute_all_kpis(df: pd.DataFrame) -> pd.DataFrame:
    """Run all KPI categories and return as a flat DataFrame."""
    all_kpis = {}
    all_kpis.update(compute_data_quality_kpis(df))
    all_kpis.update(compute_operational_kpis(df))
    all_kpis.update(compute_risk_kpis(df))

    kpi_df = pd.DataFrame([
        {"KPI": k, "Value": v} for k, v in all_kpis.items() if v is not None
    ])
    return kpi_df


def compute_dept_breakdown(df: pd.DataFrame) -> pd.DataFrame:
    """Per-department KPI breakdown."""
    if "department" not in df.columns:
        return pd.DataFrame()

    result = df.groupby("department").agg(
        records=("control_failed", "count"),
        failures=("control_failed", "sum"),
        failure_rate=("control_failed", lambda x: round(x.mean() * 100, 2)),
        avg_resolution=("resolution_days", "mean"),
        high_severity=("severity", lambda x: (x == "High").sum() if "severity" in df.columns else 0),
    ).reset_index()
    result["avg_resolution"] = result["avg_resolution"].round(2)
    return result


def export_kpi_report(df: pd.DataFrame, output_path: str = "outputs/kpi_report.xlsx"):
    """Export all KPI results to a multi-sheet Excel report."""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    kpi_summary = compute_all_kpis(df)
    dept_breakdown = compute_dept_breakdown(df)

    with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
        kpi_summary.to_excel(writer, sheet_name="KPI Summary", index=False)
        if not dept_breakdown.empty:
            dept_breakdown.to_excel(writer, sheet_name="Dept Breakdown", index=False)

    print(f"[KPI] Report saved to {output_path}")
    return kpi_summary


if __name__ == "__main__":
    INPUT = "data/processed/audit_data_clean.csv"

    if not os.path.exists(INPUT):
        print(f"[KPI] File not found: {INPUT}. Run generate_sample_data.py first.")
    else:
        df = pd.read_csv(INPUT)
        kpi_df = export_kpi_report(df)

        print("\n=== KPI SUMMARY ===")
        print(kpi_df.to_string(index=False))
