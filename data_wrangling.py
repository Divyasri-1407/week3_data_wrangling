"""Week 3 - Python & Data Wrangling
Run this script from the repository folder:
    python data_wrangling.py
"""

import pandas as pd

# 1. Load the raw dataset
df = pd.read_csv("data.csv")
print("Original dataset shape:", df.shape)
print("\nMissing values before cleaning:\n", df.isnull().sum())

# 2. Handle missing Calories using the column median.
# The missing Date is intentionally retained because its correct value is unknown.
calories_median = df["Calories"].median()
df["Calories"] = df["Calories"].fillna(calories_median)

# 3. Standardize and parse dates. Invalid or missing dates become NaT.
df["Date"] = (
    df["Date"]
    .astype("string")
    .str.replace("'", "", regex=False)
)
df["Date"] = pd.to_datetime(df["Date"], format="mixed", errors="coerce")

# 4. Remove duplicate records
df = df.drop_duplicates().copy()

# 5. Example filtering operations
sixty_minute_sessions = df[df["Duration"] == 60]
high_calorie_sessions = df[df["Calories"] > 300]
print("\n60-minute sessions:", len(sixty_minute_sessions))
print("Sessions above 300 calories:", len(high_calorie_sessions))

# 6. Create new calculated and categorical columns
df["Calories_per_Minute"] = df["Calories"] / df["Duration"]
df["Duration_Category"] = df["Duration"].apply(
    lambda duration: "Long" if duration >= 60 else "Short"
)

# 7. Investigate unusual Duration values without automatically deleting them.
# The 450-minute record is retained because the dataset alone cannot confirm
# whether it is an error. For this dataset, Q1 and Q3 are both 60, so the
# IQR rule is not useful for identifying meaningful Duration outliers.
print("\nDuration summary:\n", df["Duration"].describe())
print("\nPotential unusually long sessions (Duration > 60):\n")
print(df[df["Duration"] > 60][["Duration", "Date", "Pulse", "Maxpulse", "Calories"]])

# 8. Export the cleaned dataset
df.to_csv("cleaned_data.csv", index=False)

# 9. Final validation
print("\nFinal dataset shape:", df.shape)
print("\nFinal missing values:\n", df.isnull().sum())
print("\nFinal duplicate count:", df.duplicated().sum())
print("\nFinal columns:", df.columns.tolist())
print("\nCleaned dataset saved as cleaned_data.csv")
