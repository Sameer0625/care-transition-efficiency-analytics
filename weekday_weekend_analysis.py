
import pandas as pd
import numpy as np

# Load cleaned dataset
df = pd.read_csv("UAC_Cleaned_Dataset.csv")

df["Date"] = pd.to_datetime(df["Date"])

# Identify weekdays and weekends
df["Day_Name"] = df["Date"].dt.day_name()
df["Day_Type"] = df["Date"].dt.day_of_week.apply(
    lambda day: "Weekend" if day >= 5 else "Weekday"
)

# Calculate transition efficiency ratios
df["Transfer_Efficiency"] = np.where(
    df["CBP_Custody"] > 0,
    (df["Transferred"] / df["CBP_Custody"]) * 100,
    np.nan
)

df["Discharge_Effectiveness"] = np.where(
    df["HHS_Care"] > 0,
    (df["Discharged"] / df["HHS_Care"]) * 100,
    np.nan
)

# Compare average activity
comparison = df.groupby("Day_Type").agg(
    Observations=("Date", "count"),
    Avg_Apprehended=("Apprehended", "mean"),
    Avg_CBP_Custody=("CBP_Custody", "mean"),
    Avg_Transferred=("Transferred", "mean"),
    Avg_HHS_Care=("HHS_Care", "mean"),
    Avg_Discharged=("Discharged", "mean"),
    Avg_Transfer_Efficiency=("Transfer_Efficiency", "mean"),
    Avg_Discharge_Effectiveness=("Discharge_Effectiveness", "mean")
).round(2)

print("\nWEEKDAY VS WEEKEND ANALYSIS")
print(comparison)

print("\nOBSERVATIONS BY DAY:")
print(df["Day_Name"].value_counts())

# Save comparison results
comparison.to_csv("Weekday_Weekend_Analysis.csv")

print("\nAnalysis saved as Weekday_Weekend_Analysis.csv")
