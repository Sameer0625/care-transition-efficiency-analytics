
import pandas as pd
import numpy as np

# Load cleaned dataset
df = pd.read_csv("UAC_Cleaned_Dataset.csv")

# Convert Date column
df["Date"] = pd.to_datetime(df["Date"])

# Sort data
df = df.sort_values("Date").reset_index(drop=True)

# Calculate 30-observation rolling average
df["Discharge_Rolling_Average"] = (
    df["Discharged"].rolling(window=30).mean()
)

# Calculate 30-observation rolling standard deviation
df["Discharge_Rolling_Std"] = (
    df["Discharged"].rolling(window=30).std()
)

# Calculate coefficient of variation
df["Discharge_CV"] = (
    df["Discharge_Rolling_Std"] /
    df["Discharge_Rolling_Average"]
) * 100

# Calculate Outcome Stability Score
df["Outcome_Stability_Score"] = (
    100 / (1 + df["Discharge_CV"])
)

# Display results
print("\n========== OUTCOME STABILITY ANALYSIS ==========")

print(
    df[
        [
            "Discharge_Rolling_Average",
            "Discharge_Rolling_Std",
            "Discharge_CV",
            "Outcome_Stability_Score"
        ]
    ].describe().round(2)
)

# Save results
df.to_csv("UAC_Outcome_Stability.csv", index=False)

print("\nOutcome Stability Analysis Completed!")
print("Saved as UAC_Outcome_Stability.csv")
