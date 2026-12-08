
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("UAC_Cleaned_Dataset.csv")

df["Date"] = pd.to_datetime(df["Date"])
df = df.sort_values("Date").reset_index(drop=True)

# Calculate inflow and exits
df["Total_Inflow"] = df["Apprehended"]
df["Total_Exits"] = df["Transferred"] + df["Discharged"]

df["Difference"] = df["Total_Inflow"] - df["Total_Exits"]

# Identify imbalance direction
df["Status"] = df["Difference"].apply(
    lambda x: "Exits Higher" if x < 0
    else "Inflow Higher" if x > 0
    else "Balanced"
)

# Create groups whenever status changes
df["Group"] = (df["Status"] != df["Status"].shift()).cumsum()

# Summarize consecutive reporting observations
periods = df.groupby("Group").agg(
    Start_Date=("Date", "min"),
    End_Date=("Date", "max"),
    Status=("Status", "first"),
    Observation_Count=("Date", "count"),
    Average_Difference=("Difference", "mean")
).reset_index(drop=True)

# Keep periods where exits were higher
exit_periods = periods[
    periods["Status"] == "Exits Higher"
].copy()

print("\nSUSTAINED IMBALANCE PERIOD ANALYSIS")

print("\nAll periods with higher exits than inflow:")
print(exit_periods.to_string(index=False))

print("\nLongest consecutive reporting period:")
print(exit_periods.loc[
    exit_periods["Observation_Count"].idxmax()
].to_string())

# Save results
exit_periods.to_csv("UAC_Sustained_Imbalance_Periods.csv", index=False)

print("\nAnalysis saved successfully!")

