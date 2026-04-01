# Audit & Risk Analytics Data Quality Dashboard

## Overview
Centralized analytics operations dashboard to surface data integrity issues, track control failures, and support proactive risk management across 3 departments. Built to replace reactive, manual reporting with automated KPI tracking.

## Key Results
- **15+ data integrity KPIs** tracked across Fixed Income, Derivatives, and Risk departments
- Findings projected to save **$150K annually** through earlier detection of control failures
- Shifted team from reactive to **proactive data quality management**
- Consistent cross-functional reporting via standardized data models

## Project Structure
```
audit-risk-dashboard/
├── data/
│   ├── raw/                         # Raw input files (not tracked by git)
│   └── processed/                   # Cleaned outputs (not tracked by git)
├── src/
│   ├── generate_sample_data.py      # Generate sample data for testing
│   ├── data_transform.py            # Standardize schema, merge departments
│   ├── kpi_metrics.py               # Calculate 15+ KPIs → Excel report
│   └── control_gap_analysis.py      # Root cause analysis + cost savings
├── outputs/                         # Charts and Excel reports (auto-generated)
├── requirements.txt
└── README.md
```

## Setup
```bash
pip install -r requirements.txt
```

## Run (in order)
```bash
# Step 1: Generate sample data
python src/generate_sample_data.py

# Step 2: Standardize and transform data
python src/data_transform.py

# Step 3: Calculate KPIs → outputs/kpi_report.xlsx
python src/kpi_metrics.py

# Step 4: Control gap analysis → outputs/control_gap_findings.xlsx
python src/control_gap_analysis.py
```

## Outputs
| File | Description |
|------|-------------|
| `outputs/kpi_report.xlsx` | 15+ KPIs by department |
| `outputs/unified_data.xlsx` | Merged + standardized dataset |
| `outputs/control_gap_findings.xlsx` | Root cause summary + repeat failures |
| `outputs/failures_by_dept.png` | Bar chart of failures by department |
| `outputs/failures_over_time.png` | Monthly control failure trend |

## Tech Stack
- **Python**: Pandas, NumPy, matplotlib, openpyxl
- **SQL**: Transformation logic and aggregations
- **Excel / Tableau**: Dashboard visualization

## Skills Demonstrated
- Data quality controls and KPI tracking
- Cross-functional data transformation and modeling
- Control gap analysis and root-cause identification
- Operational performance reporting
- Cost-savings quantification from data quality improvements
