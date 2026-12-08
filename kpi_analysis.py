
import pandas as pd
import numpy as np

# Load cleaned dataset
df = pd.read_csv("UAC_Cleaned_Dataset.csv")

# Convert Date column
df["Date"] = pd.to_datetime(df["Date"])

# Sort records by date
df = df.sort_values("Date").reset_index(drop=True)

# --------------------------------
# 1. Transfer Efficiency Ratio
# --------------------------------

df["Transfer_Efficiency"] = np.where(
    df["CBP_Custody"] > 0,
    (df["Transferred"] / df["CBP_Custody"]) * 100,
    np.nan
)

# --------------------------------
# 2. Discharge Effectiveness
# --------------------------------

df["Discharge_Effectiveness"] = np.where(
    df["HHS_Care"] > 0,
    (df["Discharged"] / df["HHS_Care"]) * 100,
    np.nan
)

# --------------------------------
# 3. Pipeline Throughput
# --------------------------------

df["Pipeline_Throughput"] = np.where(
    df["Apprehended"] > 0,
    (
        (df["Transferred"] + df["Discharged"])
        / df["Apprehended"]
    ) * 100,
    np.nan
)

# Display KPI summary
kpi_columns = [
    "Transfer_Efficiency",
    "Discharge_Effectiveness",
    "Pipeline_Throughput"
]

print("\n========== KPI SUMMARY ==========")

print(df[kpi_columns].describe().round(2))

# Save KPI dataset
df.to_csv("UAC_KPI_Analysis.csv", index=False)

print("\nKPI analysis completed!")
print("Saved as UAC_KPI_Analysis.csv")