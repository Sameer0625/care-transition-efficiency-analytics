
import pandas as pd
import numpy as np

# Load cleaned dataset
df = pd.read_csv("UAC_Cleaned_Dataset.csv")

# Convert Date column
df["Date"] = pd.to_datetime(df["Date"])

# Select numerical columns
numeric_columns = [
    "Apprehended",
    "CBP_Custody",
    "Transferred",
    "HHS_Care",
    "Discharged"
]

# 1. Basic statistical analysis
print("\n========== DESCRIPTIVE STATISTICS ==========")
print(df[numeric_columns].describe().round(2))

# 2. Total values
print("\n========== TOTAL COUNTS ==========")
print(df[numeric_columns].sum())

# 3. Highest values
print("\n========== MAXIMUM VALUES ==========")
print(df[numeric_columns].max())

# 4. Lowest values
print("\n========== MINIMUM VALUES ==========")
print(df[numeric_columns].min())

# 5. Monthly analysis
df["Month"] = df["Date"].dt.to_period("M")

monthly_data = df.groupby("Month")[numeric_columns].mean()

print("\n========== MONTHLY AVERAGES ==========")
print(monthly_data.round(2))

# Save monthly analysis
monthly_data.to_csv("Monthly_Analysis.csv")

print("\nEDA Step 1 Completed!")
