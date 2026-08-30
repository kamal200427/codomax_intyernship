# Day 8 - Build the Model
# Train a Linear Regression model using Scikit-learn

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import joblib
from pathlib import Path

base_dir = Path(__file__).parent
data_file = base_dir / "student_study_scores.csv"
model_file = base_dir / "student_score_model.pkl"

# Load dataset
df = pd.read_csv(data_file)

# Feature and target
X = df[["Study_Hours"]]
y = df["Score"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create and train model
model = LinearRegression()
model.fit(X_train, y_train)

print("===== MODEL TRAINED =====")
print("Intercept:", model.intercept_)
print("Coefficient:", model.coef_[0])
print("Training samples:", len(X_train))
print("Testing samples:", len(X_test))

# Save trained model
joblib.dump(model, model_file)
print("Model saved to:", model_file)
