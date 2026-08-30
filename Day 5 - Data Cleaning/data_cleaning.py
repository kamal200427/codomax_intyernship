# Day 5 - Data Cleaning
# Handle missing values, remove duplicates and understand statistics

import pandas as pd
from pathlib import Path

input_file = Path(__file__).parent / "student_scores_dirty.csv"
output_file = Path(__file__).parent / "student_scores_clean.csv"

# 1. Load dirty dataset
df = pd.read_csv(input_file)

print("===== ORIGINAL DATA =====")
print(df)

print("\nOriginal shape:", df.shape)

# 2. Check missing values
print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

# 3. Check duplicate rows
print("\n===== DUPLICATE ROWS =====")
print("Number of duplicate rows:", df.duplicated().sum())

# 4. Remove duplicates
df = df.drop_duplicates()

# 5. Fill missing numeric values with column median
numeric_columns = ["Math", "Science", "English", "Attendance"]

for column in numeric_columns:
    df[column] = df[column].fillna(df[column].median())

# 6. Fill missing names with a label
df["Name"] = df["Name"].fillna("Unknown")

# 7. Verify missing values
print("\n===== MISSING VALUES AFTER CLEANING =====")
print(df.isnull().sum())

# 8. Verify duplicates
print("\nDuplicate rows after cleaning:", df.duplicated().sum())

# 9. Dataset statistics
print("\n===== CLEAN DATASET STATISTICS =====")
print(df.describe())

# 10. Save cleaned dataset
df.to_csv(output_file, index=False)

print("\n===== CLEAN DATASET =====")
print(df)
print("\nCleaned dataset saved to:", output_file)
