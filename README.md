# AI, ML & Data Science Internship - Day 1 to Day 5

This repository contains the solutions for the first five internship tasks.

## Folder Structure

```text
AI_ML_DataScience_Internship_Day1_Day5/
├── Day 1 - Environment Setup/
│   ├── README.md
│   ├── first_program.py
│   └── environment_check.py
├── Day 2 - Python Basics/
│   ├── README.md
│   └── python_basics.py
├── Day 3 - NumPy/
│   ├── README.md
│   └── numpy_basics.py
├── Day 4 - Pandas/
│   ├── README.md
│   ├── pandas_exploration.py
│   └── student_scores.csv
└── Day 5 - Data Cleaning/
    ├── README.md
    ├── data_cleaning.py
    └── student_scores_dirty.csv
```

## Install packages

```bash
pip install numpy pandas jupyter
```

## Git commands

```bash
git init
git add .
git commit -m "Complete Day 1 to Day 5 internship tasks"
git branch -M main
git remote add origin YOUR_GITHUB_REPOSITORY_URL
git push -u origin main
```

Replace `YOUR_GITHUB_REPOSITORY_URL` with your own GitHub repository URL.

    ## Day 6 to Day 10

    ```text
    ├── Day 6 - Data Visualization/
    │   ├── README.md
    │   └── visualization.py
    ├── Day 7 - Machine Learning Basics/
    │   ├── README.md
    │   ├── ml_basics.py
    │   └── student_study_scores.csv
    ├── Day 8 - Build the Model/
    │   ├── README.md
    │   ├── train_model.py
    │   └── student_study_scores.csv
    ├── Day 9 - Prediction/
    │   ├── README.md
    │   ├── predict_scores.py
    │   └── student_study_scores.csv
    └── Day 10 - Model Evaluation/
        ├── README.md
        ├── evaluate_model.py
        └── student_study_scores.csv
    ```

    ## Day 8 -> Day 9 -> Day 10 workflow

    Run these in order:

    ```bash
    cd "Day 8 - Build the Model"
    python train_model.py

    cd "../Day 9 - Prediction"
    python predict_scores.py

    cd "../Day 10 - Model Evaluation"
    python evaluate_model.py
    ```

    Additional package:
    ```bash
    pip install matplotlib scikit-learn joblib
    ```

