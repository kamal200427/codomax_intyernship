# Day 6 - Data Visualization
# Scatter plot, bar chart and line chart using Matplotlib

import matplotlib.pyplot as plt
import numpy as np

# Sample data
students = ["Aman", "Riya", "Rohit", "Anita", "Sumit"]
scores = [78, 92, 75, 88, 65]
study_hours = [2, 4, 3, 5, 2.5]

# 1. Scatter Plot: Study Hours vs Score
plt.figure()
plt.scatter(study_hours, scores)
plt.xlabel("Study Hours")
plt.ylabel("Score")
plt.title("Study Hours vs Student Score")
plt.grid(True)
plt.show()

# 2. Bar Chart: Student Scores
plt.figure()
plt.bar(students, scores)
plt.xlabel("Students")
plt.ylabel("Score")
plt.title("Student Scores")
plt.xticks(rotation=30)
plt.show()

# 3. Line Chart: Student Scores
plt.figure()
plt.plot(students, scores, marker="o")
plt.xlabel("Students")
plt.ylabel("Score")
plt.title("Student Score Trend")
plt.xticks(rotation=30)
plt.grid(True)
plt.show()

print("Three basic charts created successfully.")
