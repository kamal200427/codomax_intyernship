# Day 9 - Prediction
# Predict student scores from study hours

import pandas as pd
import joblib
from pathlib import Path

base_dir = Path(__file__).parent
model_file = base_dir.parent / "Day 8 - Build the Model" / "student_score_model.pkl"

if not model_file.exists():
    print("Model not found.")
    print("Run Day 8 first: train_model.py")
    raise SystemExit

model = joblib.load(model_file)

# Study hours for new students
new_students = pd.DataFrame({
    "Study_Hours": [2, 4, 6, 8, 10]
})

predictions = model.predict(new_students)

result = new_students.copy()
result["Predicted_Score"] = predictions.round(2)

print("===== PREDICTIONS =====")
print(result)

# Predict one student's score
hours = 7
single_prediction = model.predict(pd.DataFrame({"Study_Hours": [hours]}))[0]

print(f"\nPredicted score for {hours} study hours: {single_prediction:.2f}")
