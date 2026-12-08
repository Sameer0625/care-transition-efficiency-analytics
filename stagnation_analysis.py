
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("UAC_Cleaned_Dataset.csv")

df["Date"] = pd.to_datetime(df["Date"])
df = df.sort_values("Date").reset_index(drop=True)

# Define low discharge threshold
# Using 10 discharges as a descriptive threshold
threshold = 10

df["Stagnation_Status"] = df["Discharged"].apply(
    lambda value: "Low Discharge" if value <= threshold else "Normal Discharge"
)

# Create groups whenever status changes
df["Group"] = (
    df["Stagnation_Status"] != df["Stagnation_Status"].shift()
).cumsum()

# Identify consecutive low-discharge periods
stagnation_periods = df.groupby("Group").agg(
    Start_Date=("Date", "min"),
    End_Date=("Date", "max"),
    Status=("Stagnation_Status", "first"),
    Observation_Count=("Date", "count"),
    Average_Discharges=("Discharged", "mean"),
    Minimum_Discharges=("Discharged", "min")
).reset_index(drop=True)

# Keep only low-discharge periods
stagnation_periods = stagnation_periods[
    stagnation_periods["Status"] == "Low Discharge"
].copy()

# Show periods with at least 3 consecutive observations
prolonged_stagnation = stagnation_periods[
    stagnation_periods["Observation_Count"] >= 3
]

print("\nPROLONGED DISCHARGE STAGNATION ANALYSIS")

print("\nTotal low-discharge periods:", len(stagnation_periods))

print("\nProlonged stagnation periods (3 or more observations):")
print(prolonged_stagnation.to_string(index=False))

print("\nLongest stagnation period:")
if not prolonged_stagnation.empty:
    print(
        prolonged_stagnation.loc[
            prolonged_stagnation["Observation_Count"].idxmax()
        ].to_string()
    )
else:
    print("No prolonged stagnation periods found.")

# Save results
prolonged_stagnation.to_csv(
    "UAC_Prolonged_Stagnation_Analysis.csv",
    index=False
)

print("\nAnalysis saved successfully!")
