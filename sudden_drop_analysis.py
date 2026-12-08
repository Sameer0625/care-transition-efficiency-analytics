
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("UAC_Cleaned_Dataset.csv")

df["Date"] = pd.to_datetime(df["Date"])
df = df.sort_values("Date").reset_index(drop=True)

# Calculate change from previous reporting observation
df["Previous_Discharges"] = df["Discharged"].shift(1)

df["Discharge_Change"] = (
    df["Discharged"] - df["Previous_Discharges"]
)

# Calculate percentage change
df["Discharge_Percentage_Change"] = (
    df["Discharge_Change"] /
    df["Previous_Discharges"].replace(0, pd.NA)
) * 100

# Define a sudden drop as a decrease of 50% or more
threshold = -50

df["Sudden_Drop"] = (
    df["Discharge_Percentage_Change"] <= threshold
)

# Select sudden-drop observations
sudden_drops = df[df["Sudden_Drop"]].copy()

print("\nSUDDEN DISCHARGE DROP ANALYSIS")

print("\nTotal sudden drops:", len(sudden_drops))

print("\nSudden discharge drop records:")

print(
    sudden_drops[
        [
            "Date",
            "Previous_Discharges",
            "Discharged",
            "Discharge_Change",
            "Discharge_Percentage_Change"
        ]
    ].to_string(index=False)
)

# Save results
sudden_drops.to_csv(
    "UAC_Sudden_Discharge_Drops.csv",
    index=False
)

print("\nAnalysis saved successfully!")
