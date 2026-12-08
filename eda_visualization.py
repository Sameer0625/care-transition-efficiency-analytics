
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned dataset
df = pd.read_csv("UAC_Cleaned_Dataset.csv")

df["Date"] = pd.to_datetime(df["Date"])

# Set month
df["Month"] = df["Date"].dt.to_period("M")

# Numerical columns
columns = [
    "Apprehended",
    "CBP_Custody",
    "Transferred",
    "HHS_Care",
    "Discharged"
]

# Calculate monthly averages
monthly_data = df.groupby("Month")[columns].mean()

# Calculate observations per month
monthly_count = df.groupby("Month").size()

print("\nMonthly Observation Counts:")
print(monthly_count)

# Save monthly observations
monthly_count.to_csv("Monthly_Observation_Count.csv")

# Set visualization style
sns.set_theme(style="whitegrid")

# 1. Monthly apprehensions
plt.figure(figsize=(14, 5))
sns.lineplot(
    x=monthly_data.index.astype(str),
    y=monthly_data["Apprehended"],
    marker="o"
)
plt.title("Monthly Average Children Apprehended")
plt.xlabel("Month")
plt.ylabel("Average Apprehended")
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig("monthly_apprehended.png")
plt.show()

# 2. CBP custody
plt.figure(figsize=(14, 5))
sns.lineplot(
    x=monthly_data.index.astype(str),
    y=monthly_data["CBP_Custody"],
    marker="o"
)
plt.title("Monthly Average Children in CBP Custody")
plt.xlabel("Month")
plt.ylabel("Average CBP Custody")
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig("monthly_cbp_custody.png")
plt.show()

# 3. Transfers
plt.figure(figsize=(14, 5))
sns.lineplot(
    x=monthly_data.index.astype(str),
    y=monthly_data["Transferred"],
    marker="o"
)
plt.title("Monthly Average Children Transferred to HHS")
plt.xlabel("Month")
plt.ylabel("Average Transfers")
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig("monthly_transfers.png")
plt.show()

# 4. HHS Care
plt.figure(figsize=(14, 5))
sns.lineplot(
    x=monthly_data.index.astype(str),
    y=monthly_data["HHS_Care"],
    marker="o"
)
plt.title("Monthly Average Children in HHS Care")
plt.xlabel("Month")
plt.ylabel("Average HHS Care")
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig("monthly_hhs_care.png")
plt.show()

# 5. Discharges
plt.figure(figsize=(14, 5))
sns.lineplot(
    x=monthly_data.index.astype(str),
    y=monthly_data["Discharged"],
    marker="o"
)
plt.title("Monthly Average Children Discharged from HHS")
plt.xlabel("Month")
plt.ylabel("Average Discharges")
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig("monthly_discharges.png")
plt.show()

print("\nAll EDA Visualizations Generated Successfully!")
