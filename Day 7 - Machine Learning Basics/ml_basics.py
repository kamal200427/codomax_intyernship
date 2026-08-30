# Day 7 - Machine Learning Basics
# Supervised learning, train-test split and Linear Regression concepts

import pandas as pd
from sklearn.model_selection import train_test_split
from pathlib import Path

base_dir = Path(__file__).parent
data_file = base_dir / "student_study_scores.csv"

df = pd.read_csv(data_file)

print("===== DATASET =====")
print(df)

# Feature (X) and target (y)
X = df[["Study_Hours"]]
y = df["Score"]

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("\nTraining samples:", len(X_train))
print("Testing samples:", len(X_test))

print("\nX_train:")
print(X_train)

print("\ny_train:")
print(y_train)

print("\nX_test:")
print(X_test)

print("\ny_test:")
print(y_test)

print("\n===== CONCEPTS =====")
print("Supervised Learning: Learning from input data with known target values.")
print("Feature (X): Study_Hours")
print("Target (y): Score")
print("Train set: Used to learn the model.")
print("Test set: Used to evaluate the model on unseen data.")
print("Linear Regression: Finds a best-fit linear relationship between X and y.")
print("\nDay 7 task completed successfully.")
