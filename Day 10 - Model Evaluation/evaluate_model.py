# Day 10 - Model Evaluation
# Evaluate Linear Regression using MAE, MSE and R2 Score

import pandas as pd
import joblib
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

base_dir = Path(__file__).parent
data_file = base_dir / "student_study_scores.csv"
model_file = base_dir.parent / "Day 8 - Build the Model" / "student_score_model.pkl"

if not model_file.exists():
    print("Model not found.")
    print("Run Day 8 first: train_model.py")
    raise SystemExit

# Load dataset and model
df = pd.read_csv(data_file)
model = joblib.load(model_file)

X = df[["Study_Hours"]]
y = df["Score"]

# Use the same split configuration as Day 8
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Predict test data
y_pred = model.predict(X_test)

# Evaluation metrics
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("===== MODEL EVALUATION =====")
print(f"MAE      : {mae:.4f}")
print(f"MSE      : {mse:.4f}")
print(f"R² Score : {r2:.4f}")

print("\nMeaning:")
print("- MAE: Average absolute prediction error.")
print("- MSE: Average squared prediction error.")
print("- R²: How well the model explains variation in the target.")
