# Day 11 - Prediction App
# Enter study hours and get a predicted student score.

import pandas as pd
import joblib
from pathlib import Path

BASE_DIR = Path(__file__).parent
MODEL_FILE = BASE_DIR.parent / "Day 8 - Build the Model" / "student_score_model.pkl"

def main():
    print("=" * 45)
    print("      STUDENT SCORE PREDICTION APP")
    print("=" * 45)

    if not MODEL_FILE.exists():
        print("\nModel not found. Run Day 8 first:")
        print("python ../Day 8 - Build the Model/train_model.py")
        return

    model = joblib.load(MODEL_FILE)

    while True:
        value = input("\nEnter study hours (or q to quit): ").strip()

        if value.lower() == "q":
            print("Thank you for using the app!")
            break

        try:
            study_hours = float(value)

            if study_hours < 0:
                print("Study hours cannot be negative.")
                continue

            input_data = pd.DataFrame({"Study_Hours": [study_hours]})
            prediction = model.predict(input_data)[0]
            prediction = max(0, min(100, prediction))

            print(
                f"Predicted score for {study_hours:.2f} hours: "
                f"{prediction:.2f}"
            )

        except ValueError:
            print("Please enter a valid number, such as 6.5.")


if __name__ == "__main__":
    main()
