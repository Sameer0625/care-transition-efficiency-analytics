
import pandas as pd
import numpy as np

# 1. Load dataset
df = pd.read_csv("HHS_Unaccompanied_Alien_Children_Program.csv")

print("Original Dataset Shape:", df.shape)

# 2. Remove completely empty rows
df = df.dropna(how="all")

# 3. Convert Date column into datetime format
df["Date"] = pd.to_datetime(
    df["Date"],
    errors="coerce"
)

# 4. Convert numerical columns into numeric format
numeric_columns = [
    "Children apprehended and placed in CBP custody*",
    "Children in CBP custody",
    "Children transferred out of CBP custody",
    "Children in HHS Care",
    "Children discharged from HHS Care"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(
        df[column].astype(str).str.replace(",", "", regex=False),
        errors="coerce"
    )

# 5. Rename columns for easier analysis
df = df.rename(columns={
    "Children apprehended and placed in CBP custody*": "Apprehended",
    "Children in CBP custody": "CBP_Custody",
    "Children transferred out of CBP custody": "Transferred",
    "Children in HHS Care": "HHS_Care",
    "Children discharged from HHS Care": "Discharged"
})

# 6. Sort records by date
df = df.sort_values(by="Date").reset_index(drop=True)

# 7. Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 8. Check duplicate records
print("\nDuplicate Records:", df.duplicated().sum())

# 9. Check negative values
print("\nNegative Values:")
print((df.select_dtypes(include=np.number) < 0).sum())

# 10. Save cleaned dataset
df.to_csv("UAC_Cleaned_Dataset.csv", index=False)

print("\nCleaned Dataset Shape:", df.shape)
print("\nData Cleaning Completed Successfully!")
print(df.head())
