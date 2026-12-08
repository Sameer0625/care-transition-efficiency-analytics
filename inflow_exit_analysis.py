
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("UAC_Cleaned_Dataset.csv")

# Convert Date column
df["Date"] = pd.to_datetime(df["Date"])

# Calculate total inflow and successful exits
df["Total_Inflow"] = df["Apprehended"]

df["Total_Exits"] = (
    df["Transferred"] + df["Discharged"]
)

# Calculate difference between inflow and exits
df["Inflow_Exit_Difference"] = (
    df["Total_Inflow"] - df["Total_Exits"]
)

# Classify the daily reporting observation
df["Pipeline_Status"] = df["Inflow_Exit_Difference"].apply(
    lambda value: "Inflow Higher"
    if value > 0
    else "Exits Higher"
    if value < 0
    else "Balanced"
)

# Display overall results
print("\nINFLOW VS SUCCESSFUL EXITS ANALYSIS")

print("\nAverage Inflow:")
print(round(df["Total_Inflow"].mean(), 2))

print("\nAverage Successful Exits:")
print(round(df["Total_Exits"].mean(), 2))

print("\nAverage Inflow-Exit Difference:")
print(round(df["Inflow_Exit_Difference"].mean(), 2))

print("\nPipeline Status Counts:")
print(df["Pipeline_Status"].value_counts())

# Display monthly comparison
df["Month"] = df["Date"].dt.to_period("M")

monthly_analysis = df.groupby("Month").agg(
    Total_Inflow=("Total_Inflow", "sum"),
    Total_Exits=("Total_Exits", "sum"),
    Average_Inflow=("Total_Inflow", "mean"),
    Average_Exits=("Total_Exits", "mean")
).round(2)

monthly_analysis["Monthly_Difference"] = (
    monthly_analysis["Total_Inflow"] -
    monthly_analysis["Total_Exits"]
)

print("\nMONTHLY INFLOW VS EXITS:")
print(monthly_analysis.to_string())

# Save results
df.to_csv("UAC_Inflow_Exit_Analysis.csv", index=False)

monthly_analysis.to_csv("UAC_Monthly_Inflow_Exit_Analysis.csv")

print("\nAnalysis files created successfully!")
