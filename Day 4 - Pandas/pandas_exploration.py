# Day 4 - Pandas
# Load and explore the student score dataset

import pandas as pd
from pathlib import Path

file_path = Path(__file__).parent / "student_scores.csv"

# 1. Load dataset
df = pd.read_csv(file_path)

print("===== DATASET =====")
print(df)

# 2. First rows
print("\n===== FIRST 5 ROWS =====")
print(df.head())

# 3. Last rows
print("\n===== LAST 5 ROWS =====")
print(df.tail())

# 4. Rows and columns
print("\n===== SHAPE =====")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

print("\n===== COLUMN NAMES =====")
print(df.columns.tolist())

# 5. Dataset information
print("\n===== DATASET INFO =====")
df.info()

# 6. Data types
print("\n===== DATA TYPES =====")
print(df.dtypes)

# 7. Statistical summary
print("\n===== STATISTICS =====")
print(df.describe())

# 8. Select columns
print("\n===== STUDENT NAMES =====")
print(df["Name"])

print("\n===== SUBJECT SCORES =====")
print(df[["Math", "Science", "English"]])

# 9. Average scores
print("\n===== AVERAGE SCORES =====")
print(df[["Math", "Science", "English"]].mean())
