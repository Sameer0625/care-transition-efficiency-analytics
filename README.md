# Care Transition Efficiency & Placement Outcome Analytics
## 🚀 Live Dashboard

[Open Care Transition Analytics Dashboard](https://care-transition-efficiency-analytics-asxmwrej7cnmizegeiqhaf.streamlit.app)

An end-to-end data analytics project that examines the transition of unaccompanied children through the U.S. care pipeline using Python, Pandas, Plotly, and Streamlit.

## Project Overview

This project analyzes the movement of unaccompanied children through the care transition process, from apprehension and CBP custody to transfer into HHS care and eventual discharge.

The goal is to identify operational patterns, measure transition efficiency, monitor backlog changes, and highlight potential bottlenecks using data analysis and an interactive Streamlit dashboard.

## Project Objectives

- Analyze the transition of children from CBP custody to HHS care.
- Measure transfer and discharge efficiency.
- Monitor changes in combined CBP and HHS care counts.
- Identify potential bottlenecks and prolonged low-discharge periods.
- Analyze monthly placement and discharge trends.
- Examine outcome stability and sudden changes in discharge activity.
- Present findings through an interactive dashboard.

## Dataset Description

The dataset contains reporting observations with the following columns:

| Column | Description |
|---|---|
| Date | Reporting date |
| Children apprehended and placed in CBP custody | Recorded apprehension count |
| Children in CBP custody | Children reported in CBP custody |
| Children transferred out of CBP custody | Recorded transfers from CBP custody |
| Children in HHS Care | Children reported in HHS care |
| Children discharged from HHS Care | Recorded HHS discharges |

**Data preparation:** The original dataset contained 1,170 rows and 6 columns. After removing 450 completely empty rows, the cleaned dataset contained 720 observations.

The analysis covers observations from January 12, 2023, to December 21, 2025. Reporting observations are not available for every calendar day.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Streamlit

## Project Methodology

### 1. Data Cleaning
- Removed completely empty rows.
- Converted the date column into datetime format.
- Checked for missing values and duplicate records.
- Validated numerical values.
- Exported the cleaned dataset.

### 2. Exploratory Data Analysis
- Analyzed reporting trends over time.
- Examined monthly averages and observation counts.
- Compared apprehensions, transfers, HHS care, and discharges.
- Identified significant changes in reporting patterns.

### 3. KPI Analysis

| KPI | Calculation |
|---|---|
| Transfer Efficiency Ratio | Transfers / CBP Custody × 100 |
| Discharge Effectiveness | Discharges / HHS Care × 100 |
| Pipeline Throughput | Discharges / Apprehensions × 100 |
| Backlog Accumulation Rate | Change in combined CBP and HHS counts / Previous combined count × 100 |
| Outcome Stability Score | 100 / (1 + Discharge Coefficient of Variation) |

These are project-defined analytical indicators. They are not official government performance measures.

**Important interpretation:** Pipeline throughput compares aggregate reporting-period counts and does not track the same group of children from entry to discharge. A value above 100% should not be interpreted as a success rate.

### 4. Bottleneck and Trend Analysis
- Backlog accumulation analysis.
- Sustained inflow and exit imbalance exploration.
- Prolonged low-discharge period detection.
- Sudden discharge reduction detection.
- Weekday and Sunday reporting comparisons.
- Outcome stability analysis.

## Streamlit Dashboard

The interactive dashboard provides:

- Care Pipeline Flow Visualization.
- Transfer and Discharge Efficiency KPI panels.
- Bottleneck Detection Charts.
- Month-over-Month Placement Trends.
- Outcome Trend Analysis.
- KPI Ratio Trend selection.
- Threshold-Based Alerts.
- Date Range Filtering.

## Key Findings

- The cleaned dataset contains 720 reporting observations.
- The overall transfer efficiency ratio is approximately 69.10%.
- The overall discharge effectiveness ratio is approximately 2.37%.
- The aggregate pipeline throughput indicator is approximately 250.32%.
- The average backlog accumulation rate is approximately -0.12%.
- The project-defined outcome stability score is approximately 3.63.

The dataset also shows substantial changes in recorded activity during early 2025. These changes require careful interpretation because the data alone cannot establish whether they resulted from operational changes, reporting changes, or other factors.

## Repository Structure

```text
Care-Transition-Efficiency-Analytics/
│
├── app.py
├── data_cleaning.py
├── eda_analysis.py
├── eda_visualization.py
├── kpi_analysis.py
├── backlog_analysis.py
├── outcome_stability.py
├── weekday_weekend_analysis.py
├── inflow_exit_analysis.py
├── imbalance_period_analysis.py
├── stagnation_analysis.py
├── sudden_drop_analysis.py
│
├── HHS_Unaccompanied_Alien_Children_Program.csv
├── UAC_Cleaned_Dataset.csv
├── Monthly_Analysis.csv
├── Monthly_Observation_Count.csv
├── UAC_KPI_Analysis.csv
├── UAC_Backlog_Analysis.csv
├── UAC_Outcome_Stability.csv
├── UAC_Inflow_Exit_Analysis.csv
├── UAC_Monthly_Inflow_Exit_Analysis.csv
├── UAC_Sustained_Imbalance_Periods.csv
├── UAC_Prolonged_Stagnation_Analysis.csv
├── UAC_Sudden_Discharge_Drops.csv
├── Weekday_Weekend_Analysis.csv
│
├── monthly_apprehended.png
├── monthly_cbp_custody.png
├── monthly_transfers.png
├── monthly_hhs_care.png
├── monthly_discharges.png
│
├── requirements.txt
└── .gitignore
```

## How to Run the Project Locally

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Folder

```bash
cd Care-Transition-Efficiency-Analytics
```

### 3. Create a Virtual Environment

```bash
python3 -m venv .venv
```

### 4. Activate the Virtual Environment

**macOS / Linux**

```bash
source .venv/bin/activate
```

**Windows**

```bash
.venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Streamlit Dashboard

```bash
streamlit run app.py
```

The dashboard will open in your browser.

## Project Deliverables

- Cleaned dataset and analytical outputs.
- Python data cleaning and analysis scripts.
- Interactive Streamlit dashboard.
- KPI and bottleneck analysis.
- Research paper and executive summary (to be added).

## Limitations

- Reporting observations are not available for every calendar day.
- CBP custody and HHS care counts represent reported stock measures, not unique case totals.
- Aggregate ratios do not measure individual children's processing time or outcomes.
- Discharges are not necessarily equivalent to verified sponsor reunifications.
- Backlog changes do not directly measure individual waiting times.
- Alert thresholds are project-defined and are not official government standards.

## Author

**Sameer Kurakula**  
B.Tech – Computer Science and Engineering (Data Science)  
Ballari Institute of Technology and Management

**Technical Skills:** Python | SQL | Pandas | NumPy | Data Analysis | Data Visualization | Streamlit

[LinkedIn](https://www.linkedin.com/in/sameer-kurakula-053003390/)

---

*This project was completed as part of a Data Science internship with Unified Mentor.*
