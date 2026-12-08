
import pandas as pd
import numpy as np

# Load cleaned dataset
df = pd.read_csv("UAC_Cleaned_Dataset.csv")

# Convert Date column
df["Date"] = pd.to_datetime(df["Date"])

# Sort data by date
df = df.sort_values("Date").reset_index(drop=True)

# Calculate changes in backlog
df["CBP_Backlog_Change"] = df["CBP_Custody"].diff()

df["HHS_Backlog_Change"] = df["HHS_Care"].diff()

# Calculate total backlog
df["Total_Backlog"] = df["CBP_Custody"] + df["HHS_Care"]

# Calculate total backlog change
df["Total_Backlog_Change"] = df["Total_Backlog"].diff()

# Backlog Accumulation Rate (%)
df["Backlog_Accumulation_Rate"] = (
    df["Total_Backlog_Change"] /
    df["Total_Backlog"].shift(1)
) * 100

# Display results
print("\n========== BACKLOG ANALYSIS ==========")

print(
    df[
        [
            "CBP_Backlog_Change",
            "HHS_Backlog_Change",
            "Total_Backlog_Change",
            "Backlog_Accumulation_Rate"
        ]
    ].describe().round(2)
)

# Save results
df.to_csv("UAC_Backlog_Analysis.csv", index=False)

print("\nBacklog analysis completed!")
print("Saved as UAC_Backlog_Analysis.csv")
